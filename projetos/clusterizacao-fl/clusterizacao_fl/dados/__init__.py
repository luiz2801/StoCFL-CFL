"""Dados dos clientes: geração das partições (`gerar_particoes`) e leitura (`ParticionadorBase`)."""
from clusterizacao_fl.dados.conjunto import ConjuntoDeDados, ParticionadorBase
from clusterizacao_fl.dados.dirichlet import CIFAR100Dirichlet, MNISTDirichlet, particionar_dirichlet
from clusterizacao_fl.dados.rotacao import CIFAR10Rotacionado, MNISTRotacionado
from clusterizacao_fl.dados import grupos_de_rotulos


def gerar_particoes(args):
    """Gera em `args.save_dir` a partição que os argumentos pedem (`--process 1`); o resto do pipeline só a lê.

    A escolha segue `--dataset`, `--label_groups` e `--dirichlet_alpha`:
      - cifar100 com `--label_groups`: grupos de superclasses; sem ele, Dirichlet;
      - mnist com `--dirichlet_alpha`: Dirichlet; com `--label_groups`: 4 grupos de classes; senão, rotação em `k` ângulos;
      - cifar com `--label_groups`: 4 grupos de classes (k = 4); senão, rotação em 2 ângulos.
    """
    if args.dataset == "cifar100":
        if args.label_groups:
            grupos_de_rotulos.gerar_particoes_cifar100(args.root, args.save_dir, args.n, args.k, args.seed, args.mix)
        else:
            CIFAR100Dirichlet(args.root, args.save_dir).gerar_particoes(args.n, args.dirichlet_alpha, args.seed)
    elif args.dataset == "mnist":
        if args.dirichlet_alpha is not None:
            MNISTDirichlet(args.root, args.save_dir).gerar_particoes(args.n, args.dirichlet_alpha, args.seed)
        elif args.label_groups:
            grupos_de_rotulos.gerar_particoes_mnist(args.root, args.save_dir, args.n, args.seed, args.mix)
        else:
            MNISTRotacionado(args.root, args.save_dir).gerar_particoes(
                angulos=[360 * i / args.k for i in range(args.k)], fatias=args.n // args.k)
    elif args.dataset == "cifar":
        if args.label_groups:
            grupos_de_rotulos.gerar_particoes_cifar10(args.root, args.save_dir, args.n, args.seed, args.mix)
        else:
            CIFAR10Rotacionado(args.root, args.save_dir).gerar_particoes(fatias=int(args.n / 2))
