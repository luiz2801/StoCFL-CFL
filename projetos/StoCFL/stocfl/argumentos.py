"""Argumentos de linha de comando do pipeline e a validação deles.

Os nomes dos argumentos (`--com_round`, `--num_per_round`, `--split_from`...) são os do script antigo
`StoCFL-FCC+CFL-split.py` e não mudam (D-103): os notebooks, os JSONs e os orquestradores dependem deles.
"""
import argparse

from stocfl.cenarios import CENARIOS, aplicar_cenario
from stocfl.dados.grupos_de_rotulos import GRUPOS_DE_CLASSES
from stocfl.memoria import limite_de_imagens

# nº de grupos reais (`--k`) de cada dataset quando o `--k` não é dado
K_PADRAO = {"mnist": 4, "cifar": 2, "cifar100": 1}


def criar_parser():
    parser = argparse.ArgumentParser(description="Pipeline do StoCFL, do CFL e do StoCFL + CFL tardio")
    parser.add_argument("--cenario", type=str, required=True, choices=sorted(CENARIOS),
                        help="stocfl, cfl ou stocfl_cfl_tardio (ver stocfl/cenarios.py)")

    # servidor
    parser.add_argument("--n", type=int, help="nº de clientes")
    parser.add_argument("--com_round", type=int, help="nº de rodadas")
    parser.add_argument("--num_per_round", type=int, help="clientes sorteados por rodada")

    # treino dos clientes
    parser.add_argument("--batch_size", type=int)
    parser.add_argument("--lr", type=float, default=0.1)
    parser.add_argument("--epochs", type=int, default=5)
    parser.add_argument("--mu", type=float, default=0.05, help="peso do termo proximal (o lambda do artigo)")

    # clusterização
    parser.add_argument("--obbs", type=int, default=None, help="tamanho do lote do gradiente do Psi (None = dataset inteiro)")
    parser.add_argument("--tau", type=float, default=0.5, help="limiar de cosseno para fundir clusters")
    parser.add_argument("--train", type=int, default=1, help="0 = só clusterização, sem treino")
    parser.add_argument("--seed", type=int)

    # dados
    parser.add_argument("--dataset", type=str, default="cifar", help="mnist, cifar ou cifar100")
    parser.add_argument("--k", type=int, default=None, help="nº de grupos reais (rotações ou grupos de classes)")
    parser.add_argument("--process", type=int, default=0, help="1 = gera as partições dos dados antes de rodar")
    # rótulos non-IID por grupos de classes: MNIST ou CIFAR-10 sem rotação (k = 4) ou CIFAR-100 por superclasses
    parser.add_argument("--label_groups", type=int, default=0)
    # com --label_groups: fração das amostras de cada cliente tirada do dataset inteiro (0 = grupos disjuntos, 1 = IID)
    parser.add_argument("--mix", type=float, default=0.0)
    # MNIST, CIFAR-10 ou CIFAR-100 sem rotação, rótulos Dirichlet(alpha) entre os clientes (exige k = 1)
    parser.add_argument("--dirichlet_alpha", type=float, default=None)

    # clientes desbalanceados (D-118): cada cliente fica com n_i ~ U{tam_min..tam_max} amostras da sua fatia
    parser.add_argument("--tam_min", type=int, default=None, help="menor nº de amostras de um cliente (com --tam_max)")
    parser.add_argument("--tam_max", type=int, default=None, help="maior nº de amostras de um cliente (com --tam_min)")
    # memória limitada (D-118): a cada rodada o cliente treina numa única amostra que cabe em memoria_kib * fracao_memoria
    parser.add_argument("--memoria_kib", type=int, default=None, help="memória do cliente em KiB (None = sem limite)")
    parser.add_argument("--fracao_memoria", type=float, default=0.5, help="fração da memória para as imagens de treino")
    parser.add_argument("--psi_dados", type=str, default="inteiro", choices=["inteiro", "amostra"],
                        help="com --memoria_kib: o Psi no dataset inteiro (em lotes que cabem) ou na amostra da rodada")
    # FedAvg ponderado pelo nº de imagens com que cada cliente treinou na rodada (D-120); None = 1 com --memoria_kib, 0 sem
    parser.add_argument("--fedavg_ponderado", type=int, default=None, choices=[0, 1])

    # dropout com retorno (0 = desligado: o sorteio de num_per_round é o de sempre)
    parser.add_argument("--drop", type=float, default=0.0, help="probabilidade de um cliente disponível cair numa rodada, em [0, 1)")
    parser.add_argument("--drop_rounds", type=int, default=1, help="L_max: cada ausência dura U{1..L_max} rodadas")

    # divisão pelo CFL; as quatro flags marcadas "cenário" são preenchidas por `--cenario`
    parser.add_argument("--split", type=int, default=None, help="cenário: 1 = o CFL divide clusters, 0 = só o StoCFL")
    parser.add_argument("--after_split", type=str, default=None, choices=["none", "reanchor", "cannot_link"],
                        help="cenário: o que fazer depois de uma divisão aceita")
    parser.add_argument("--stocfl", type=int, default=None, help="cenário: 0 = o CFL isolado (um cluster com todos e sem fusões)")
    parser.add_argument("--eps1", type=float, default=None, help="CFL: divide só se ||média dW|| < eps1")
    parser.add_argument("--eps2", type=float, default=None, help="CFL: e se max ||dW_i|| > eps2")
    parser.add_argument("--gamma_max", type=float, default=0.5, help="CFL: aceita se gamma_max < sqrt((1 - alpha_cross_max) / 2)")
    parser.add_argument("--split_from", type=int, default=None, help="cenário: nenhuma divisão antes desta rodada (contada do 0)")
    # 1 = os vetores do servidor (Psi, modelos, dW, médias e cossenos) na GPU; não é idêntico bit a bit ao 0
    parser.add_argument("--gpu_server", type=int, default=0)
    return parser


def ler_argumentos(argv=None):
    """Lê a linha de comando, aplica o cenário, completa o `--k` e o `--fedavg_ponderado` e valida.

    Devolve o `Namespace` pronto para o pipeline.
    """
    parser = criar_parser()
    args = parser.parse_args(argv)
    try:
        aplicar_cenario(args)
    except ValueError as erro:
        parser.error(str(erro))
    if args.k is None:
        args.k = K_PADRAO[args.dataset]
    if args.fedavg_ponderado is None:
        args.fedavg_ponderado = int(args.memoria_kib is not None)
    try:
        validar(args)
    except ValueError as erro:
        parser.error(str(erro))
    return args


def validar(args):
    """Confere as combinações de argumentos que o pipeline aceita. Levanta `ValueError` com o motivo da recusa."""
    def exigir(condicao, mensagem):
        if not condicao:
            raise ValueError(mensagem)

    cifar100_ou_mnist = args.dataset in ("mnist", "cifar100")
    exigir(cifar100_ou_mnist or args.k == 2 or (args.label_groups and args.k == len(GRUPOS_DE_CLASSES))
           or (args.dirichlet_alpha is not None and args.k == 1),
           "cifar só aceita k = 2 (ou k = 4 com --label_groups, ou k = 1 com --dirichlet_alpha)")
    exigir(args.n % args.k == 0, "n precisa ser divisível por k")
    exigir(0 <= args.drop < 1, "drop precisa estar em [0, 1)")
    exigir(args.drop_rounds >= 1, "drop_rounds precisa ser >= 1")
    exigir(args.drop == 0 or args.num_per_round <= args.n, "num_per_round precisa ser <= n")
    exigir(args.train or not args.split, "a divisão precisa de --train 1 (o sinal do CFL é a atualização do modelo do cluster)")
    exigir(not args.split or (args.eps1 is not None and args.eps2 is not None), "a divisão precisa de --eps1 e --eps2")
    exigir(not args.split or (args.num_per_round == args.n and args.drop == 0), "a divisão precisa de todos os clientes em toda rodada")
    exigir(args.stocfl or (args.split and args.after_split == "none"), "--stocfl 0 (o CFL isolado) precisa de --split 1 e --after_split none")
    exigir(args.split_from == 0 or (args.split and args.stocfl and 0 < args.split_from < args.com_round),
           "--split_from precisa de --split 1, --stocfl 1 e 0 < R < com_round")
    exigir(not args.label_groups or (args.dataset in ("mnist", "cifar") and args.k == len(GRUPOS_DE_CLASSES))
           or (args.dataset == "cifar100" and 20 % args.k == 0 and args.dirichlet_alpha is None),
           "label_groups precisa de mnist ou cifar com k = 4, ou de cifar100 com k divisor de 20")
    exigir(args.dirichlet_alpha is None or (args.k == 1 and args.dirichlet_alpha > 0 and not args.label_groups),
           "dirichlet_alpha precisa de k = 1, alpha > 0 e não combina com --label_groups")
    exigir(args.dataset != "cifar100" or (args.dirichlet_alpha is not None) != bool(args.label_groups),
           "cifar100 precisa de --dirichlet_alpha ou de --label_groups, um dos dois")
    exigir(args.mix == 0 or (args.label_groups and 0 < args.mix <= 1), "mix precisa de --label_groups e 0 < mix <= 1")
    sem_rotacao = args.dirichlet_alpha is not None or bool(args.label_groups)
    exigir((args.tam_min is None) == (args.tam_max is None), "--tam_min e --tam_max vão juntos")
    exigir(args.tam_min is None or 1 <= args.tam_min <= args.tam_max, "os tamanhos precisam de 1 <= tam_min <= tam_max")
    exigir(args.tam_min is None or sem_rotacao, "--tam_min e --tam_max precisam de --dirichlet_alpha ou de --label_groups")
    exigir(args.memoria_kib is None or sem_rotacao, "--memoria_kib precisa de --dirichlet_alpha ou de --label_groups")
    exigir(args.memoria_kib is None or (args.memoria_kib > 0 and 0 < args.fracao_memoria <= 1),
           "a memória precisa de memoria_kib > 0 e 0 < fracao_memoria <= 1")
    exigir(args.memoria_kib is None or limite_de_imagens(args.dataset, args.memoria_kib, args.fracao_memoria) >= 1,
           "o orçamento de memória não cabe nem uma imagem")
    exigir(args.psi_dados == "inteiro" or args.memoria_kib is not None, "--psi_dados amostra precisa de --memoria_kib")
