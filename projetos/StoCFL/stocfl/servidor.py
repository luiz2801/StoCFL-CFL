"""Servidor do StoCFL (Zeng et al.), com o treino bi-nível e, opcionalmente, a divisão dos clusters pelo CFL.

Os três cenários do projeto passam por este servidor e só diferem nas flags (ver `cenarios.py`):
  - StoCFL: `--split 0`, o servidor só observa, funde e treina;
  - CFL: `--stocfl 0`, todos os clientes começam num cluster, nada se funde e a `DivisaoCFL` divide;
  - StoCFL + CFL tardio: `--split 1 --split_from R`, o StoCFL agrupa sozinho até a rodada R e depois a `DivisaoCFL` pode dividir.

Estado do servidor e invariantes (guia, seção 4.5):
  1. o id de um cluster vivo é o menor id de cliente entre os membros, e o cluster vivo `k` contém o cliente `k`;
  2. a soma dos tamanhos dos clusters é `num_clientes`;
  3. `psi[i]` é calculado uma vez, na mesma âncora (muda só com a reancoragem do CFL);
  4. todo cluster com mais de um membro só tem clientes já observados.
"""
import os
import random
from copy import deepcopy

import numpy as np
import torch
from fedlab.core.model_maintainer import ModelMaintainer
from fedlab.utils import Aggregators, Logger, SerializationTool

from stocfl.avaliacao import avaliar_por_classe
from stocfl.disponibilidade import Disponibilidade
from stocfl.divisao_cfl import DivisaoCFL
from stocfl.memoria import BYTES_POR_IMAGEM, orcamento_em_bytes
from stocfl.similaridade import (centro_do_cluster, matriz_de_cossenos, matriz_de_cossenos_em_bloco,
                                           ordenar_pares)


class ServidorStoCFL(ModelMaintainer):
    """Servidor da simulação: sorteia os clientes, clusteriza, treina e (se `args.split`) divide pelo CFL.

    `model_parameters`, `_model`, `cuda` e `gpu` vêm do `ModelMaintainer` do FedLab. Os modelos circulam como vetores 1-D
    serializados (`SerializationTool.serialize_model`) e entram no `nn.Module` com `deserialize_model`.
    """

    def __init__(self, modelo, cuda, treinador, args):
        super().__init__(modelo, cuda)
        self.treinador = treinador
        self.args = args
        self.client_num = treinador.client_num
        self.ids_clientes = list(range(self.client_num))
        self.tau = args.tau

        # cada cliente começa como um cluster sozinho
        self.membros_do_cluster = {i: [i] for i in range(self.client_num)}  # cluster -> ids dos clientes (cluster morto: lista vazia)
        self.cluster_do_cliente = list(range(self.client_num))  # cliente -> id do cluster atual
        self.modelo_do_cluster = {}  # cluster -> pesos (criado sob demanda, na primeira vez que o cluster é sorteado)
        self.psi = {}  # cliente -> Psi, calculado na primeira vez que o cliente é sorteado

        self.modelo_global = deepcopy(self.model_parameters)
        self.ancora = SerializationTool.serialize_model(self._model)  # pesos iniciais; só a reancoragem do CFL a troca
        self.disponibilidade = Disponibilidade(self.client_num, args.drop, args.drop_rounds, args.seed)

        if args.gpu_server:
            dispositivo = next(self._model.parameters()).device
            self.modelo_global, self.ancora = self.modelo_global.to(dispositivo), self.ancora.to(dispositivo)
        else:
            dispositivo = "cpu"
        # pesos do FedAvg, no dispositivo dos modelos: com --fedavg_ponderado 1 (padrão com --memoria_kib; D-118, D-120), o nº
        # de imagens com que cada cliente treinou na rodada, que o FedLab normaliza pela soma; senão, pesos iguais, como antes
        if args.fedavg_ponderado:
            self.pesos_do_fedavg = lambda amostras: torch.tensor(amostras, dtype=torch.float32, device=dispositivo)
        elif args.gpu_server:
            self.pesos_do_fedavg = lambda amostras: torch.ones(len(amostras), device=dispositivo)
        else:
            self.pesos_do_fedavg = lambda amostras: None  # pesos padrão do FedLab (na CPU)

        self.psi_cos = None  # matriz n x n dos cossenos entre os Psi (nan para clientes ainda não observados)
        self.psi_cos_log = []  # por observação e por reancoragem: {"round", "why", "cos"}
        self.rodada = 0
        self.divisao = DivisaoCFL(self)

    def numero_de_clusters(self):
        return len([membros for membros in self.membros_do_cluster.values() if membros])

    # ------------------------------------------------------------------ uma execução inteira

    def executar(self):
        """Roda `--com_round` rodadas e grava os registros de cada uma em `args.dir` (`*.pkl`, ver guia, seção 4.10)."""
        registro_particoes = []  # partição (cluster -> membros) depois da fusão, uma por rodada
        registro_acuracias = []  # {"cluster", "global", "cluster_recall", "global_recall"} por rodada
        registro_indisponiveis = []  # clientes indisponíveis por rodada (só com --drop)
        registro_acuracias_por_cliente = []  # por rodada: acurácia do modelo do cluster de cada cliente e do global por grupo
        registro_normas = []  # por rodada: as entradas do critério do CFL de cada cluster com 2+ membros
        linha_do_tempo = []  # por rodada: o que o StoCFL (observar e fundir) e o CFL (candidatos, critério, divisão) fizeram
        clusters_antes = 0
        if self.treinador.limite is not None:
            self.registrar_memoria()
        for rodada in range(self.args.com_round):
            self.rodada = rodada
            clientes_da_rodada = self._sortear_clientes(rodada, registro_indisponiveis)
            self.args.exp_logger.info("Starting round {}/{}, client id this round {}".format(rodada, self.args.com_round, clientes_da_rodada))

            # fase 1: o Psi dos clientes ainda não observados (o psi.pkl não é gravado: ~6,5 MB por cliente em toda rodada;
            # os cossenos vão para o psi_cos.pkl)
            nao_observados = [cid for cid in clientes_da_rodada if cid not in self.psi.keys()]
            for cid, psi in zip(nao_observados, self.treinador.observar(nao_observados, self.ancora, rodada)):
                self.psi[cid] = psi
            if nao_observados:
                self.atualizar_cosseno_psi(rodada, "observe")

            # fase 2: clusterização (com --stocfl 0, o CFL isolado: um cluster com todos na rodada 0 e nenhuma fusão depois)
            if self.args.stocfl:
                clusters_sorteados = sorted({self.cluster_do_cliente[i] for i in clientes_da_rodada})
                centros = [centro_do_cluster(self.psi, self.membros_do_cluster[c]) for c in clusters_sorteados]
                self.fundir_clusters(clusters_sorteados, centros)
            elif rodada == 0:
                for i in self.ids_clientes[1:]:
                    self.unir(self.ids_clientes[0], i)
            self.registrar_particao()
            clusters_apos_stocfl = self.numero_de_clusters()
            registro_particoes.append(deepcopy(self.membros_do_cluster))
            torch.save(registro_particoes, "{}/cluster.pkl".format(self.args.dir))

            # fase 3: otimização bi-nível (o passo do CFL só roda depois do treino)
            cfl = {"ran": False, "candidates": 0, "fired": 0, "accepted": 0, "rejected": 0, "reanchor": False}
            if self.args.train and not clientes_da_rodada:
                # rodada vazia (ninguém disponível): o FedAvg precisa de lista não vazia, e fica uma entrada por rodada
                registro_acuracias.append({"cluster": [], "global": [], "cluster_recall": [], "global_recall": []})
                torch.save(registro_acuracias, "{}/accuracy.pkl".format(self.args.dir))
            elif self.args.train:
                atualizacoes = self._treinar_rodada(rodada, clientes_da_rodada, registro_acuracias, registro_acuracias_por_cliente)
                normas = self.divisao.normas_dos_clusters(atualizacoes)
                registro_normas.append(normas)
                torch.save(registro_normas, "{}/norms.pkl".format(self.args.dir))
                if self.args.split and rodada >= self.args.split_from:
                    cfl = self.divisao.passo_de_divisao(rodada, normas, atualizacoes)
            linha_do_tempo.append({"round": rodada, "stocfl": {"ran": bool(clientes_da_rodada), "clients": len(clientes_da_rodada),
                                                               "observed": len(nao_observados), "clusters_before": clusters_antes,
                                                               "clusters_after": clusters_apos_stocfl}, "cfl": cfl,
                                   "clusters_end": self.numero_de_clusters()})
            clusters_antes = self.numero_de_clusters()
            torch.save(linha_do_tempo, "{}/timeline.pkl".format(self.args.dir))
            self.args.exp_logger.info("Round {}, timeline: StoCFL {} ({} -> {} clusters), CFL {}".format(
                rodada, "ran" if clientes_da_rodada else "idle", linha_do_tempo[-1]["stocfl"]["clusters_before"], clusters_apos_stocfl,
                "split {} (candidates {}, fired {}, rejected {})".format(cfl["accepted"], cfl["candidates"], cfl["fired"], cfl["rejected"])
                if cfl["accepted"] else "no split (candidates {}, fired {}, rejected {})".format(cfl["candidates"], cfl["fired"], cfl["rejected"])
                if cfl["ran"] else "off"))
            torch.save(self.divisao.eventos, "{}/split_events.pkl".format(self.args.dir))

    def _sortear_clientes(self, rodada, registro_indisponiveis):
        """Os `num_per_round` clientes da rodada, em ordem crescente.

        Com `--drop > 0`, o sorteio é só entre os disponíveis (todos participam se houver menos que `num_per_round`; se não
        houver nenhum, a rodada fica vazia) e os indisponíveis vão para o log e para o `availability.pkl`.
        """
        if self.args.drop > 0:
            disponivel = self.disponibilidade.avancar()
            ids_disponiveis = [c for c in self.ids_clientes if disponivel[c]]
            indisponiveis = [c for c in self.ids_clientes if not disponivel[c]]
            self.args.exp_logger.info("Round {}/{}, unavailable {}".format(rodada, self.args.com_round, indisponiveis))
            registro_indisponiveis.append(indisponiveis)
            torch.save(registro_indisponiveis, "{}/availability.pkl".format(self.args.dir))
            return sorted(random.sample(ids_disponiveis, min(self.args.num_per_round, len(ids_disponiveis))))
        return sorted(random.sample(self.ids_clientes, self.args.num_per_round))

    def _treinar_rodada(self, rodada, clientes_da_rodada, registro_acuracias, registro_acuracias_por_cliente):
        """Treina os clientes da rodada, atualiza o modelo global e os dos clusters, e avalia. Devolve `{cliente: dW}`.

        `dW` é a atualização de cada cliente sobre o modelo do cluster dele, o sinal do CFL.
        """
        for id in clientes_da_rodada:
            if self.cluster_do_cliente[id] not in self.modelo_do_cluster.keys():
                self.modelo_do_cluster[self.cluster_do_cliente[id]] = deepcopy(self.ancora)
        modelos_dos_clusters = [self.modelo_do_cluster[self.cluster_do_cliente[i]] for i in clientes_da_rodada]
        modelos_treinados, globais_treinados, amostras = self.treinador.treinar(
            clientes_da_rodada, modelos_dos_clusters, self.modelo_global, rodada)
        # train devolve tensores novos, então a diferença não altera os modelos dos clusters
        atualizacoes = {cid: modelos_treinados[i] - modelos_dos_clusters[i] for i, cid in enumerate(clientes_da_rodada)}

        # modelo global: FedAvg dos globais treinados (ponderado pelas imagens de cada cliente na rodada, com --fedavg_ponderado 1)
        self.modelo_global = Aggregators.fedavg_aggregate(globais_treinados, self.pesos_do_fedavg(amostras))

        # modelo de cada cluster sorteado: FedAvg dos treinados pelos membros sorteados, com os mesmos pesos
        acuracias_globais, recalls_globais, precisoes_globais = [], [], []
        acuracia = {"cluster": [], "global": None, "cluster_recall": [], "global_recall": None,
                    "cluster_precision": [], "global_precision": None}
        # cada modelo é testado uma vez por conjunto de teste na rodada: (cluster, grupo) e ("global", grupo) -> (perda,
        # acurácia, recall, precisão), reaproveitado por avaliar_clientes; mesmos modelos e lotes, então mesmos resultados (D-074)
        avaliacoes = {}
        clusters_sorteados, atualizacoes_por_cluster = self.agrupar_por_cluster(clientes_da_rodada, modelos_treinados)
        _, amostras_por_cluster = self.agrupar_por_cluster(clientes_da_rodada, amostras)
        for cluster, atualizacoes_do_cluster, amostras_do_cluster in zip(clusters_sorteados, atualizacoes_por_cluster, amostras_por_cluster):
            self.modelo_do_cluster[cluster] = Aggregators.fedavg_aggregate(atualizacoes_do_cluster, self.pesos_do_fedavg(amostras_do_cluster))
            SerializationTool.deserialize_model(self._model, self.modelo_do_cluster[cluster])

            # o cluster é testado no conjunto de teste do grupo do seu primeiro membro
            membros = self.membros_do_cluster[cluster]
            grupo = int(membros[0] * self.args.k / self.args.n)
            lotes_de_teste = self.treinador.obter_lotes_de_teste(grupo)
            perda, acc, recall, precisao = avaliacoes[(cluster, grupo)] = avaliar_por_classe(
                self._model, torch.nn.CrossEntropyLoss(), lotes_de_teste)
            self.args.exp_logger.info("Round {}, Cluster {} - Global Test loss: {:.4f}, acc: {:.4f}".format(rodada, cluster, perda, acc))
            acuracia["cluster"].append(acc)
            acuracia["cluster_recall"].append(recall)
            acuracia["cluster_precision"].append(precisao)

            # modelo global no mesmo teste (ele não muda neste laço: uma avaliação por grupo)
            if ("global", grupo) not in avaliacoes:
                SerializationTool.deserialize_model(self._model, self.modelo_global)
                avaliacoes[("global", grupo)] = avaliar_por_classe(self._model, torch.nn.CrossEntropyLoss(), lotes_de_teste)
            _, acc, recall, precisao = avaliacoes[("global", grupo)]
            acuracias_globais.append(acc)
            recalls_globais.append(list(recall))  # uma cópia por cluster, como quando cada um tinha a sua avaliação
            precisoes_globais.append(list(precisao))
        acuracia["global"] = acuracias_globais
        acuracia["global_recall"] = recalls_globais
        acuracia["global_precision"] = precisoes_globais
        registro_acuracias.append(acuracia)
        torch.save(registro_acuracias, "{}/accuracy.pkl".format(self.args.dir))
        self.args.exp_logger.info("Round {}, Global acc: {}".format(rodada, acuracias_globais))

        registro_acuracias_por_cliente.append(self.avaliar_clientes(avaliacoes))
        torch.save(registro_acuracias_por_cliente, "{}/accuracy_clients.pkl".format(self.args.dir))
        return atualizacoes

    # ------------------------------------------------------------------ clusterização

    def cluster_atual(self, i):
        """Cluster que contém o cluster `i` agora (`i` pode ter sido absorvido antes na mesma rodada), como em `unir`."""
        return i if i in self.membros_do_cluster[i] else self.cluster_do_cliente[i]

    def fundir_clusters(self, clusters_sorteados, centros):
        """Funde os clusters sorteados cujos centros têm `cos > tau`, do par mais parecido para o menos.

        Percorre os pares em ordem decrescente de cosseno e para no primeiro que não passa de `tau`. Como a fusão é
        transitiva, o resultado é um *single-linkage* com limiar `tau`: `A~B` e `B~C` juntam `A, B, C` mesmo com `cos(A, C) < tau`.
        Grava o `cos_rec.log` (os pares da última rodada com fusão possível). Uma fusão que junta clientes separados por uma
        divisão do CFL é registrada como `remerge` e, com `--after_split cannot_link`, é pulada.
        """
        if len(clusters_sorteados) <= 1:
            return
        if self.args.gpu_server:
            # um produto de matrizes na GPU, em float64, no lugar do laço de pares em float32 na CPU (~7.000 pares de vetores
            # de 1,6 M de entradas com ~120 clusters); só o triângulo superior é lido
            matriz = matriz_de_cossenos_em_bloco(centros).tolist()
        else:
            matriz = matriz_de_cossenos(centros)
        pares_ordenados, cossenos = ordenar_pares(matriz, clusters_sorteados, decrescente=True)

        arquivo = "{}/cos_rec.log".format(self.args.dir)
        if os.path.exists(arquivo):
            os.remove(arquivo)
        logger_da_matriz = Logger("matrix", arquivo)
        for par in pares_ordenados:
            logger_da_matriz.info("%s:%f" % (par, cossenos[par]))

        for par in pares_ordenados:
            cluster_a, cluster_b = int(par.split(',')[0]), int(par.split(',')[1])
            if cossenos[par] > self.tau:
                a, b = self.cluster_atual(cluster_a), self.cluster_atual(cluster_b)
                if a == b:
                    continue
                pares_de_clientes = np.ix_(self.membros_do_cluster[a], self.membros_do_cluster[b])
                if self.divisao.proibidas[pares_de_clientes].any():
                    self.divisao.eventos["blocked"].append({"round": self.rodada, "clusters": [a, b], "cos": cossenos[par]})
                    continue
                if self.divisao.separadas[pares_de_clientes].any():
                    self.divisao.eventos["remerges"].append({"round": self.rodada, "clusters": [a, b], "cos": cossenos[par],
                                                             "pairs": int(self.divisao.separadas[pares_de_clientes].sum())})
                    self.args.exp_logger.info("Round {}, remerge of clusters {} and {} (cos {:.4f})".format(self.rodada, a, b, cossenos[par]))
                self.unir(cluster_a, cluster_b)
            else:
                break

    def unir(self, i, j):
        """Une os clusters `i` e `j` (union-find com relabel imediato) e fica com o menor id.

        (a) Se `i` já foi absorvido nesta rodada (`i` não está em `membros_do_cluster[i]`), vale o cluster atual do cliente
        `i`; idem `j`. (b) O id que sobra é o menor. (c) Modelo: se `|C_i| < |C_j|` e `j` tem modelo, `i` herda o de `j` (o
        cluster maior "vence"); senão `i` mantém o seu. (d) Os membros de `j` passam para `i`, `j` esvazia e perde o modelo.
        """
        if i not in self.membros_do_cluster[i]:
            i = self.cluster_do_cliente[i]

        if j not in self.membros_do_cluster[j]:
            j = self.cluster_do_cliente[j]

        if i == j:
            return

        if i > j:
            i, j = j, i

        if len(self.membros_do_cluster[i]) < len(self.membros_do_cluster[j]):
            if j in self.modelo_do_cluster.keys():
                self.modelo_do_cluster[i] = self.modelo_do_cluster[j]

        self.membros_do_cluster[i] += self.membros_do_cluster[j]
        for id in self.membros_do_cluster[j]:
            self.cluster_do_cliente[id] = i
        self.membros_do_cluster[j] = []  # cluster morto

        if j in self.modelo_do_cluster.keys():
            self.modelo_do_cluster.pop(j)

    def agrupar_por_cluster(self, ids_dos_clientes, itens):
        """Agrupa `itens` (um por cliente, por exemplo os modelos treinados) pelo cluster atual de cada cliente.

        Devolve `(ids_dos_clusters_presentes, listas)`, em ordem crescente de id de cluster.
        """
        por_cluster = [[] for _ in range(self.treinador.client_num)]
        for id, item in zip(ids_dos_clientes, itens):
            por_cluster[self.cluster_do_cliente[id]].append(item)

        clusters_presentes = []
        listas = []
        for i, lista in enumerate(por_cluster):
            if len(lista) > 0:
                clusters_presentes.append(i)
                listas.append(deepcopy(lista))
        return clusters_presentes, listas

    def registrar_particao(self):
        """Reescreve o `cluster_rec.log` com a partição atual e confere que cada cliente está em exatamente um cluster."""
        arquivo = "{}/cluster_rec.log".format(self.args.dir)
        if os.path.exists(arquivo):
            os.remove(arquivo)
        logger_da_particao = Logger("cluster", arquivo)

        total = 0
        for cluster, membros in self.membros_do_cluster.items():
            if len(membros) > 0:
                logger_da_particao.info("cluster id {} - {}".format(cluster, sorted(membros)))
                total += len(membros)
        assert total == self.client_num

    def registrar_memoria(self):
        """Grava o `memoria.pkl` (`--memoria_kib`, D-118): o orçamento, o limite de imagens e o `n_i` de cada cliente.

        A amostra de cada cliente em cada rodada não é gravada: é `memoria.sortear_amostra(n_i, limite, seed, rodada, cid)`,
        determinística, e o nº de imagens com que ele treina é sempre `min(n_i, limite)`.
        """
        tamanhos = self.treinador.tamanhos_dos_clientes()
        registro = {"memoria_kib": self.args.memoria_kib, "fracao_memoria": self.args.fracao_memoria,
                    "orcamento_bytes": orcamento_em_bytes(self.args.memoria_kib, self.args.fracao_memoria),
                    "bytes_por_imagem": BYTES_POR_IMAGEM[self.args.dataset], "limite": self.treinador.limite,
                    "psi_dados": self.args.psi_dados, "tamanhos": tamanhos}
        torch.save(registro, "{}/memoria.pkl".format(self.args.dir))
        self.args.exp_logger.info("Memory: {} images per round ({} bytes); client sizes {}; {} of {} clients above the limit".format(
            self.treinador.limite, registro["orcamento_bytes"], tamanhos, sum(t > self.treinador.limite for t in tamanhos), len(tamanhos)))

    # ------------------------------------------------------------------ Psi e avaliação

    def atualizar_cosseno_psi(self, rodada, motivo):
        """Recalcula a matriz dos cossenos entre os `Psi` dos clientes observados e a acrescenta ao `psi_cos.pkl`.

        `motivo` é "observe" (clientes novos) ou "reanchor" (depois da reancoragem do CFL).
        """
        ids = sorted(self.psi.keys())
        cossenos = np.full((self.client_num, self.client_num), np.nan)
        cossenos[np.ix_(ids, ids)] = matriz_de_cossenos_em_bloco([self.psi[i] for i in ids])
        self.psi_cos = cossenos
        self.psi_cos_log.append({"round": rodada, "why": motivo, "cos": cossenos.astype(np.float32)})
        torch.save(self.psi_cos_log, "{}/psi_cos.pkl".format(self.args.dir))

    def avaliar_clientes(self, avaliacoes=None):
        """Acurácia do modelo do cluster de cada cliente no teste do grupo dele, e do global em cada grupo.

        Um cluster que mistura grupos é testado em cada um. `avaliacoes` traz os testes que `_treinar_rodada` já fez na
        rodada, com os mesmos modelos (D-074); só os que faltam rodam aqui.
        """
        avaliacoes = {} if avaliacoes is None else avaliacoes
        grupo = lambda cid: int(cid * self.args.k / self.args.n)
        criterio = torch.nn.CrossEntropyLoss()
        acuracia_do_cluster = [None] * self.client_num
        recall_do_cluster = [None] * self.client_num  # recall por classe, para ponderar pela distribuição de rótulos do cliente
        precisao_do_cluster = [None] * self.client_num  # precisão por classe, idem (D-121)
        for c, membros in self.membros_do_cluster.items():
            if not membros or c not in self.modelo_do_cluster.keys():
                continue
            for g in sorted({grupo(i) for i in membros}):
                if (c, g) not in avaliacoes:
                    SerializationTool.deserialize_model(self._model, self.modelo_do_cluster[c])
                    avaliacoes[(c, g)] = avaliar_por_classe(self._model, criterio, self.treinador.obter_lotes_de_teste(g))
                _, acc, recall, precisao = avaliacoes[(c, g)]
                for i in membros:
                    if grupo(i) == g:
                        acuracia_do_cluster[i], recall_do_cluster[i], precisao_do_cluster[i] = acc, recall, precisao
        SerializationTool.deserialize_model(self._model, self.modelo_global)
        for g in range(self.args.k):
            if ("global", g) not in avaliacoes:
                avaliacoes[("global", g)] = avaliar_por_classe(self._model, criterio, self.treinador.obter_lotes_de_teste(g))
        avaliacao_global = [avaliacoes[("global", g)] for g in range(self.args.k)]
        return {"cluster": acuracia_do_cluster, "global": [e[1] for e in avaliacao_global],
                "cluster_recall": recall_do_cluster, "global_recall": [e[2] for e in avaliacao_global],
                "cluster_precision": precisao_do_cluster, "global_precision": [e[3] for e in avaliacao_global]}
