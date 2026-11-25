"""Divisão de clusters pelo CFL de Sattler et al., aplicada sobre os clusters do StoCFL (D-057, D-058, D-097, D-098).

Depois do treino de cada rodada, o servidor chama `DivisaoCFL.passo_de_divisao`:
  1. candidatos: os clusters com 2+ membros cujos `Psi` têm algum par de cosseno `<= tau` (clientes que não se fundiriam
     sozinhos). Com `--stocfl 0` (CFL isolado) todo cluster com 2+ membros é candidato e o `tau` não é usado;
  2. critério do CFL sobre as atualizações `dW` dos membros no modelo do cluster: `||média dW|| < eps1` e
     `max ||dW_i|| > eps2` (o cluster está perto de um ponto estacionário e os clientes ainda puxam em direções diferentes);
  3. bipartição pelo Algoritmo 1 do CFL, sobre o cosseno dos `dW`; é aceita se `gamma_max < sqrt((1 - alpha_cross_max) / 2)`.
     Os dois lados ficam com uma cópia do modelo do cluster pai;
  4. depois de uma divisão aceita, `--after_split` escolhe: nada (`none`), uma nova âncora no modelo global treinado com o
     `Psi` de todos os clientes recalculado (`reanchor`) ou um *cannot-link* entre os clientes dos dois lados (`cannot_link`).

Com `--split_from R` (CFL tardio) o passo só roda a partir da rodada R; as normas são gravadas desde a rodada 0.
O passo exige todos os clientes em toda rodada (`--num_per_round = --n`, sem `--drop`).
"""
from copy import deepcopy

import numpy as np
import torch

from clusterizacao_fl.similaridade import matriz_de_cossenos_em_bloco


def bipartir(similaridades):
    """Algoritmo 1 do CFL (`Server.cluster_clients` em `clustered-federated-learning/fl_devices.py`).

    Funde os pares do mais para o menos parecido até sobrarem dois clusters. `similaridades` é a matriz de cossenos; os
    dois lados são devolvidos como arrays de posições nessa matriz.
    """
    M = len(similaridades)
    clusters = [{i} for i in range(M)]
    for s in np.argsort(-similaridades, axis=None, kind="stable"):
        i1, i2 = int(s) // M, int(s) % M
        fundidos = [c for c in clusters if i1 in c or i2 in c]
        clusters = [c for c in clusters if c not in fundidos] + [set().union(*fundidos)]
        if len(clusters) == 2:
            break
    lado1, lado2 = [np.array(sorted(c)) for c in clusters]
    return lado1, lado2


class DivisaoCFL:
    """Estado e passos da divisão pelo CFL. Age sobre o `ServidorStoCFL` que a criou (`self.servidor`)."""

    def __init__(self, servidor):
        self.servidor = servidor
        n = servidor.client_num
        self.separadas = np.zeros((n, n), dtype=bool)  # pares de clientes postos em lados opostos por uma divisão aceita
        self.proibidas = np.zeros((n, n), dtype=bool)  # cannot-link: pares que não podem voltar a se fundir (só com `cannot_link`)
        # divisões (aceitas e rejeitadas), refusões (fusões que juntam clientes separados), fusões bloqueadas e reancoragens
        self.eventos = {"splits": [], "remerges": [], "blocked": [], "reanchors": []}

    def menor_cosseno_psi(self, membros):
        """Menor cosseno entre os `Psi` de dois membros distintos do cluster."""
        sub = self.servidor.psi_cos[np.ix_(membros, membros)]
        return sub[~np.eye(len(membros), dtype=bool)].min()

    def normas_dos_clusters(self, atualizacoes):
        """Entradas do critério do CFL de cada cluster com 2+ membros que treinaram na rodada.

        `atualizacoes` é `{cliente: dW}`. Cada entrada traz o cluster, os membros, `||média dW||`, `max ||dW_i||` e o menor
        cosseno entre os `Psi` do cluster (`psi_min`).
        """
        saida = []
        for c, membros in self.servidor.membros_do_cluster.items():
            parte = sorted(i for i in membros if i in atualizacoes)
            if len(parte) < 2:
                continue
            dW = torch.stack([atualizacoes[i] for i in parte])
            saida.append({"cluster": c, "members": parte, "mean_norm": dW.mean(dim=0).norm().item(),
                          "max_norm": dW.norm(dim=1).max().item(), "psi_min": float(self.menor_cosseno_psi(membros))})
        return saida

    def passo_de_divisao(self, rodada, normas, atualizacoes):
        """Candidatos, critério e divisão da rodada. Devolve o resumo (`ran`, `candidates`, `fired`, `accepted`, ...) da `timeline.pkl`."""
        args = self.servidor.args
        aceita = False
        resumo = {"ran": True, "candidates": 0, "fired": 0, "accepted": 0, "rejected": 0, "reanchor": False}
        for entrada in normas:
            if args.stocfl and entrada["psi_min"] > self.servidor.tau:  # todos os pares se fundiriam sozinhos: nada a conferir
                continue
            resumo["candidates"] += 1
            if not (entrada["mean_norm"] < args.eps1 and entrada["max_norm"] > args.eps2):
                continue
            resumo["fired"] += 1
            c, parte = entrada["cluster"], entrada["members"]
            S = matriz_de_cossenos_em_bloco([atualizacoes[i] for i in parte])
            lado1_pos, lado2_pos = bipartir(S)
            alpha = float(S[np.ix_(lado1_pos, lado2_pos)].max())
            ok = args.gamma_max < np.sqrt((1 - alpha) / 2)
            lado1, lado2 = [parte[j] for j in lado1_pos], [parte[j] for j in lado2_pos]
            self.eventos["splits"].append({"round": rodada, "cluster": c, "sides": [lado1, lado2], "alpha_cross_max": alpha,
                                           "mean_norm": entrada["mean_norm"], "max_norm": entrada["max_norm"], "accepted": bool(ok)})
            args.exp_logger.info("Round {}, Cluster {} - CFL split {}: {} | {} (alpha_cross_max {:.4f})".format(
                rodada, c, "accepted" if ok else "rejected", lado1, lado2, alpha))
            resumo["accepted" if ok else "rejected"] += 1
            if ok:
                self.dividir(c, lado1, lado2)
                aceita = True
        if aceita:
            self.servidor.registrar_particao()
            if args.after_split == "reanchor":
                self.reancorar(rodada)
                resumo["reanchor"] = True
        return resumo

    def dividir(self, c, lado1, lado2):
        """Divide o cluster `c` nos dois lados: o lado com o cliente `c` fica com o id `c`, e o outro com o menor id dos seus
        clientes, cujo cluster está vazio (invariante 1). Os dois lados começam com uma cópia do modelo do pai."""
        servidor = self.servidor
        fica, sai = (lado1, lado2) if c in lado1 else (lado2, lado1)
        novo = min(sai)
        assert not servidor.membros_do_cluster[novo], "cluster {} is not empty".format(novo)
        servidor.membros_do_cluster[c] = sorted(fica)
        servidor.membros_do_cluster[novo] = sorted(sai)
        for i in sai:
            servidor.cluster_do_cliente[i] = novo
        if c in servidor.modelo_do_cluster.keys():
            servidor.modelo_do_cluster[novo] = deepcopy(servidor.modelo_do_cluster[c])
        self.separadas[np.ix_(fica, sai)] = True
        self.separadas[np.ix_(sai, fica)] = True
        if servidor.args.after_split == "cannot_link":
            self.proibidas[np.ix_(fica, sai)] = True
            self.proibidas[np.ix_(sai, fica)] = True

    def reancorar(self, rodada):
        """"Novo modelo global": o modelo global treinado vira a âncora e todo cliente observado recebe o `Psi` de novo."""
        servidor = self.servidor
        servidor.ancora = deepcopy(servidor.modelo_global)
        ids = sorted(servidor.psi.keys())
        for cid, psi in zip(ids, servidor.treinador.observar(ids, servidor.ancora)):
            servidor.psi[cid] = psi
        servidor.atualizar_cosseno_psi(rodada, "reanchor")
        self.eventos["reanchors"].append({"round": rodada})
        servidor.args.exp_logger.info("Round {}, reanchor: Psi of {} clients computed again at the global model".format(rodada, len(ids)))
