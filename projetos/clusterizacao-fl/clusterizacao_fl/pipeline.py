"""O pipeline completo de uma execução: dados, modelo, treinador, pasta de logs e servidor.

É o que `pipelines/executar_pipeline.py` chama, para qualquer dos três cenários (`cenarios.py`).
"""
import os
import time
from copy import deepcopy

import torch
from fedlab.utils import Logger

from clusterizacao_fl import caminhos
from clusterizacao_fl.argumentos import K_PADRAO
from clusterizacao_fl.dados import gerar_particoes
from clusterizacao_fl.modelos import MODELO_POR_DATASET
from clusterizacao_fl.sementes import fixar_sementes
from clusterizacao_fl.servidor import ServidorStoCFL
from clusterizacao_fl.treino import TreinadorClientes, TreinadorClientesNaGPU


def sufixo_do_cenario(args):
    """Sufixo das pastas de dados e de logs que distingue a configuração dos dados (D-029, D-061, D-093).

    Vazio no caso padrão (`--k` igual ao padrão do dataset, sem Dirichlet, sem grupos de rótulos e sem mistura); senão
    soma `_k{k}`, `_a{alpha}`, `_lg` e `_m{mix}`. Na pasta de logs os `_` viram `-`.
    """
    sufixo = "" if args.k == K_PADRAO[args.dataset] else "_k{}".format(args.k)
    if args.dirichlet_alpha is not None:
        sufixo += "_a{}".format(args.dirichlet_alpha)
    if args.label_groups:
        sufixo += "_lg"
    if args.mix > 0:
        sufixo += "_m{}".format(args.mix)
    return sufixo


def nome_da_pasta_de_logs(args, sufixo):
    """`runs-split-rotated-<dataset>-n<n>-p<m>-seed<seed>-lambda<mu><sufixo>[-drop<d>-r<L>]-tau<tau><variante>-time-<hora>`.

    A pasta traz o `tau`, a variante (`-nosplit`, `-split-<after_split>` ou `-cflonly`, e `-from<R>` com o CFL tardio) e os
    segundos, para execuções com `tau` diferente no mesmo minuto não se misturarem. Os notebooks e os orquestradores
    procuram as pastas por este padrão: não o mude.
    """
    marca_do_dropout = "-drop{}-r{}".format(args.drop, args.drop_rounds) if args.drop > 0 else ""
    variante = ("-split-{}".format(args.after_split) if args.split else "-nosplit") if args.stocfl else "-cflonly"
    if args.split_from:
        variante += "-from{}".format(args.split_from)
    return "runs-split-rotated-{}-n{}-p{}-seed{}-lambda{}{}{}-tau{}{}-time-{}".format(
        args.dataset, args.n, args.num_per_round, args.seed, args.mu, sufixo.replace("_", "-"), marca_do_dropout,
        args.tau, variante, args.time_stamp)


def executar_pipeline(args):
    """Roda a simulação que `args` descreve (já validados por `argumentos.ler_argumentos`)."""
    fixar_sementes(args.seed)
    if args.gpu_server and not torch.cuda.is_available():
        raise RuntimeError("--gpu_server 1 precisa de uma GPU")

    sufixo = sufixo_do_cenario(args)
    args.root = caminhos.dir_dados_brutos(args.dataset)
    args.save_dir = caminhos.dir_particoes(args.dataset, args.n, args.seed, sufixo)

    if args.process:
        print("Gerando as partições dos dados...")
        gerar_particoes(args)

    modelo = MODELO_POR_DATASET[args.dataset]()
    classe_do_treinador = TreinadorClientesNaGPU if args.gpu_server else TreinadorClientes
    treinador = classe_do_treinador(deepcopy(modelo), args, cuda=torch.cuda.is_available())

    args.time_stamp = time.strftime('%m-%d-%H:%M:%S', time.localtime())
    pasta = caminhos.dir_da_execucao(nome_da_pasta_de_logs(args, sufixo))
    os.makedirs(pasta, exist_ok=True)
    args.exp_logger = Logger("StoCFL", "{}/rotated_{}.log".format(pasta, args.dataset))
    args.exp_logger.info(str(args))
    args.dir = pasta

    servidor = ServidorStoCFL(deepcopy(modelo), torch.cuda.is_available(), treinador, args)
    servidor.executar()
    return pasta
