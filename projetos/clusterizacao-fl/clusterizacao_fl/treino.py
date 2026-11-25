"""Os "clientes" simulados: um só `nn.Module` que carrega os pesos de cada cliente antes de calcular o `Psi` ou treinar."""
from copy import deepcopy

import torch
from fedlab.core.client.serial_trainer import SerialTrainer
from fedlab.utils import SerializationTool
from tqdm import tqdm

from clusterizacao_fl.dados import ParticionadorBase


def calcular_psi(treinador, ancora, lotes_de_treino):
    """`Psi(D) = Normalize(grad l(ancora; D))` do artigo: um único gradiente em todo o dataset, sem passo de treino.

    O gradiente é acumulado por lotes, então o tamanho do lote não muda o resultado (~1e-8 de diferença). O modelo fica
    em modo `eval`, para que um dropout do modelo não torne o `Psi` aleatório: o artigo define `Psi` como função de `D`.
    """
    criterio = torch.nn.CrossEntropyLoss(reduction="sum")
    SerializationTool.deserialize_model(treinador._model, ancora)
    treinador._model.eval()
    treinador._model.zero_grad()
    for dados, rotulos in lotes_de_treino:
        if treinador.cuda:
            dados, rotulos = dados.cuda(treinador.gpu), rotulos.cuda(treinador.gpu)
        criterio(treinador._model(dados), rotulos).backward()
    gradiente = SerializationTool.serialize_model_gradients(treinador._model)
    return gradiente / gradiente.norm()


class TreinadorClientes(SerialTrainer):
    """Simula todos os clientes em sequência, com um único modelo, sobre as partições gravadas em `args.save_dir`.

    A interface que o servidor usa: `client_num`, `observar`, `treinar` e `obter_lotes_de_teste`.
    """

    def __init__(self, modelo, args, cuda=False, logger=None):
        super().__init__(modelo, 0, cuda, logger)
        self.args = args
        self.dados = ParticionadorBase(root=args.root, save_dir=args.save_dir)
        self.client_num = args.n  # atributo do SerialTrainer do FedLab
        self.otimizador = torch.optim.SGD(self._model.parameters(), lr=self.args.lr)  # SGD sem momentum: sem estado a compartilhar
        # (cliente, tamanho do lote, tipo) -> lista de lotes (dados, rótulos), lida do disco uma só vez
        self.lotes_em_memoria = {}

    def obter_lotes(self, id, tamanho_do_lote=None, tipo="train"):
        """Lotes do cliente `id` (ou do teste do grupo `id`, com `tipo="test"`), guardados em memória (CPU).

        Os arquivos não mudam durante a execução e o `DataLoader` não embaralha, então os lotes são sempre os mesmos:
        ler o arquivo e empilhar as amostras de novo a cada chamada só gastaria tempo (D-049).
        """
        chave = (id, tamanho_do_lote, tipo)
        if chave not in self.lotes_em_memoria:
            self.lotes_em_memoria[chave] = list(self.dados.carregar_lotes(id, tamanho_do_lote, tipo))
        return self.lotes_em_memoria[chave]

    def obter_lotes_de_teste(self, grupo):
        """Lotes do conjunto de teste do grupo `grupo` (lotes de 4096)."""
        return self.obter_lotes(grupo, tamanho_do_lote=4096, tipo="test")

    def observar(self, ids_dos_clientes, ancora):
        """Fase 1 do StoCFL: o `Psi` de cada cliente na âncora, sem treinar. `--obbs` é o tamanho do lote (None = dataset inteiro)."""
        psis = []
        for id in ids_dos_clientes:
            lotes = self.obter_lotes(id, self.args.obbs)
            psis.append(calcular_psi(self, ancora, lotes))
        return psis

    def treinar(self, ids_dos_clientes, modelos_dos_clusters, modelo_global):
        """Fase 3 do StoCFL: cada cliente treina o modelo do seu cluster (com termo proximal) e o modelo global (CE pura).

        Devolve `(modelos_dos_clusters_treinados, modelos_globais_treinados)`, na ordem de `ids_dos_clientes`.
        """
        modelos_treinados = []
        for id, modelo_do_cluster in zip(tqdm(ids_dos_clientes), modelos_dos_clusters):
            lotes = self.obter_lotes(id, self.args.batch_size)
            modelos_treinados.append(self._treinar_com_termo_proximal(modelo_do_cluster, modelo_global, lotes))

        globais_treinados = []
        for id in tqdm(ids_dos_clientes):
            lotes = self.obter_lotes(id, self.args.batch_size)
            globais_treinados.append(self._treinar_sozinho(modelo_global, lotes))

        return modelos_treinados, globais_treinados

    def _treinar_sozinho(self, parametros, lotes):
        """Treino local simples (entropia cruzada) a partir de `parametros`; devolve os pesos treinados."""
        criterio = torch.nn.CrossEntropyLoss()
        SerializationTool.deserialize_model(self._model, parametros)
        self._model.train()
        for _ in range(self.args.epochs):
            for dados, rotulos in lotes:
                if self.cuda:
                    dados, rotulos = dados.cuda(self.gpu), rotulos.cuda(self.gpu)
                previsoes = self._model(dados)
                perda = criterio(previsoes, rotulos)
                self.otimizador.zero_grad()
                perda.backward()
                self.otimizador.step()
        return self.model_parameters

    def _treinar_com_termo_proximal(self, parametros, modelo_global, lotes):
        """Treino local com `perda = CE + (mu/2) * ||w - modelo_global||^2` (termo proximal, como o FedProx).

        O `mu` (`--mu`) é o `lambda` do artigo e puxa o modelo do cluster para o global. Devolve os pesos treinados.
        """
        criterio = torch.nn.CrossEntropyLoss()
        SerializationTool.deserialize_model(self._model, parametros)

        modelo_congelado = deepcopy(self._model)
        SerializationTool.deserialize_model(modelo_congelado, modelo_global)

        self._model.train()
        for _ in range(self.args.epochs):
            for dados, rotulos in lotes:
                if self.cuda:
                    dados, rotulos = dados.cuda(self.gpu), rotulos.cuda(self.gpu)

                previsoes = self._model(dados)
                perda_ce = criterio(previsoes, rotulos)
                distancia = 0.0
                for w0, w in zip(modelo_congelado.parameters(), self._model.parameters()):
                    distancia += torch.sum(torch.pow(w - w0, 2))

                perda = perda_ce + 0.5 * self.args.mu * distancia
                self.otimizador.zero_grad()
                perda.backward()
                self.otimizador.step()
        return self.model_parameters


class TreinadorClientesNaGPU(TreinadorClientes):
    """`--gpu_server 1`: os modelos treinados e os `Psi` ficam na GPU, sem a cópia para a CPU que o `SerializationTool`
    do FedLab faz com cada um."""

    @property
    def model_parameters(self):
        return torch.cat([param.data.view(-1) for param in self._model.parameters()])

    def observar(self, ids_dos_clientes, ancora):
        dispositivo = next(self._model.parameters()).device
        return [psi.to(dispositivo) for psi in super().observar(ids_dos_clientes, ancora)]
