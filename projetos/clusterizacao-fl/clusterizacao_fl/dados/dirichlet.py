"""Rótulos non-IID por Dirichlet: MNIST e CIFAR-100 sem rotação (um só grupo de teste, `k = 1`)."""
import os

import numpy as np
import torch
from fedlab.utils.dataset.functional import hetero_dir_partition
from torchvision import datasets, transforms

from clusterizacao_fl.dados.conjunto import ConjuntoDeDados, ParticionadorBase


def particionar_dirichlet(rotulos, n, alpha, seed, tamanho_minimo=50, num_classes=10):
    """Divide as amostras entre `n` clientes com rótulos non-IID: para cada classe, proporções `~ Dir(alpha)`.

    Usa `hetero_dir_partition` do FedLab, com o balanceamento dele (quem já passou de `amostras/n` não recebe mais), e
    repete até todo cliente ter `tamanho_minimo` amostras. Ele usa o `np.random` global e **não limita as tentativas**,
    então o estado do gerador é semeado com `seed` e **restaurado** na saída: o resultado é determinístico por
    `(alpha, seed)` e o resto da execução não muda. Devolve `{cliente: índices das amostras}`.
    """
    estado = np.random.get_state()
    np.random.seed(seed)
    try:
        return hetero_dir_partition(np.asarray(rotulos), n, num_classes, alpha, tamanho_minimo)
    finally:
        np.random.set_state(estado)


class MNISTDirichlet(ParticionadorBase):
    """MNIST sem rotação, com rótulos Dirichlet entre os `n` clientes e um só teste (o MNIST de teste inteiro)."""

    def gerar_particoes(self, n, alpha, seed, tamanho_minimo=50):
        self.criar_pastas()
        mnist = datasets.MNIST(self.root, train=True, download=True)
        particao = particionar_dirichlet(mnist.targets.numpy(), n, alpha, seed, tamanho_minimo)
        para_tensor = transforms.ToTensor()
        dados, rotulos = [], []
        for x, y in mnist:
            dados.append(para_tensor(x))
            rotulos.append(y)
        for cid in range(n):
            conjunto = ConjuntoDeDados([dados[i] for i in particao[cid]], [rotulos[i] for i in particao[cid]])
            torch.save(conjunto, os.path.join(self.dir, "train", "data{}.pkl".format(cid)))

        mnist_teste = datasets.MNIST(self.root, train=False)
        conjunto = ConjuntoDeDados([para_tensor(x) for x, _ in mnist_teste], mnist_teste.targets)
        torch.save(conjunto, os.path.join(self.dir, "test", "data0.pkl"))


class CIFAR100Dirichlet(ParticionadorBase):
    """CIFAR-100 sem rotação, com rótulos Dirichlet (D-071), no mesmo formato de `MNISTDirichlet`."""

    def gerar_particoes(self, n, alpha, seed, tamanho_minimo=50):
        self.criar_pastas()
        normalizar = transforms.Compose([transforms.ToTensor(), transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])
        treino = datasets.CIFAR100(self.root, train=True, download=True)
        particao = particionar_dirichlet(treino.targets, n, alpha, seed, tamanho_minimo, num_classes=100)
        dados = [normalizar(x) for x, _ in treino]
        for cid in range(n):
            conjunto = ConjuntoDeDados([dados[i] for i in particao[cid]], [treino.targets[i] for i in particao[cid]])
            torch.save(conjunto, os.path.join(self.dir, "train", "data{}.pkl".format(cid)))

        teste = datasets.CIFAR100(self.root, train=False)
        conjunto = ConjuntoDeDados([normalizar(x) for x, _ in teste], teste.targets)
        torch.save(conjunto, os.path.join(self.dir, "test", "data0.pkl"))
