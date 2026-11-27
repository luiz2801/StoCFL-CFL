"""Dados dos clientes: geração das partições (`gerar_particoes`) e leitura (`ParticionadorBase`)."""
from stocfl.dados.conjunto import ConjuntoDeDados, ParticionadorBase
from stocfl.dados.dirichlet import CIFAR10Dirichlet, CIFAR100Dirichlet, MNISTDirichlet, particionar_dirichlet
from stocfl.dados.rotacao import CIFAR10Rotacionado, MNISTRotacionado
from stocfl.dados import grupos_de_rotulos
from stocfl.dados.tamanhos import reduzir_ao_tamanho, sortear_tamanhos


def gerar_particoes(args):
    """Gera em `args.save_dir` a partição que os argumentos pedem (`--process 1`); o resto do pipeline só a lê.

    A escolha segue `--dataset`, `--label_groups` e `--dirichlet_alpha`:
      - cifar100 com `--label_groups`: grupos de superclasses; sem ele, Dirichlet;
      - mnist com `--dirichlet_alpha`: Dirichlet; com `--label_groups`: 4 grupos de classes; senão, rotação em `k` ângulos;
      - cifar com `--dirichlet_alpha`: Dirichlet (D-121); com `--label_groups`: 4 grupos de classes (k = 4); senão,
        rotação em 2 ângulos.

    Com `--tam_min` e `--tam_max` (D-118, só Dirichlet e grupos de rótulos), cada cliente fica com `n_i` amostras,
    sorteadas por `sortear_tamanhos`.
    """
    tamanhos = None
    if args.tam_min is not None:
        tamanhos = sortear_tamanhos(args.n, args.tam_min, args.tam_max, args.seed)
    if args.dataset == "cifar100":
        if args.label_groups:
            grupos_de_rotulos.gerar_particoes_cifar100(args.root, args.save_dir, args.n, args.k, args.seed, args.mix, tamanhos)
        else:
            CIFAR100Dirichlet(args.root, args.save_dir).gerar_particoes(args.n, args.dirichlet_alpha, args.seed, tamanhos=tamanhos)
    elif args.dataset == "mnist":
        if args.dirichlet_alpha is not None:
            MNISTDirichlet(args.root, args.save_dir).gerar_particoes(args.n, args.dirichlet_alpha, args.seed, tamanhos=tamanhos)
        elif args.label_groups:
            grupos_de_rotulos.gerar_particoes_mnist(args.root, args.save_dir, args.n, args.seed, args.mix, tamanhos)
        else:
            MNISTRotacionado(args.root, args.save_dir).gerar_particoes(
                angulos=[360 * i / args.k for i in range(args.k)], fatias=args.n // args.k)
    elif args.dataset == "cifar":
        if args.dirichlet_alpha is not None:
            CIFAR10Dirichlet(args.root, args.save_dir).gerar_particoes(args.n, args.dirichlet_alpha, args.seed, tamanhos=tamanhos)
        elif args.label_groups:
            grupos_de_rotulos.gerar_particoes_cifar10(args.root, args.save_dir, args.n, args.seed, args.mix, tamanhos)
        else:
            CIFAR10Rotacionado(args.root, args.save_dir).gerar_particoes(fatias=int(args.n / 2))
