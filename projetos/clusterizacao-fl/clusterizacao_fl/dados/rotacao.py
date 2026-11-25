"""Partições por rotação: o MNIST em `k` ângulos e o CIFAR-10 em 2 (os grupos reais são as rotações)."""
import os

import torch
from fedlab.utils.dataset.slicing import random_slicing
from torchvision import datasets, transforms

from clusterizacao_fl.dados.conjunto import ConjuntoDeDados, ParticionadorBase


class MNISTRotacionado(ParticionadorBase):
    """Rotated MNIST: o MNIST inteiro rotacionado em cada ângulo de `angulos`, repartido em `fatias` partes IID.

    O cliente `cid = índice_do_ângulo * fatias + fatia`. O teste é um arquivo por ângulo.
    """

    def gerar_particoes(self, angulos=(0, 90, 180, 270), fatias=100):
        self.criar_pastas()
        mnist = datasets.MNIST(self.root, train=True, download=True)
        cid = 0
        para_tensor = transforms.ToTensor()
        for angulo in angulos:
            dados_rotacionados = []
            rotulos = []
            particao = random_slicing(mnist, fatias)
            for x, y in mnist:
                x = para_tensor(transforms.functional.rotate(x, angulo))
                dados_rotacionados.append(x)
                rotulos.append(y)
            for _, indices in particao.items():
                dados = [dados_rotacionados[i] for i in indices]
                rotulos_do_cliente = [rotulos[i] for i in indices]
                torch.save(ConjuntoDeDados(dados, rotulos_do_cliente), os.path.join(self.dir, "train", "data{}.pkl".format(cid)))
                cid += 1

        mnist_teste = datasets.MNIST(self.root, train=False)
        rotulos = mnist_teste.targets
        for i, angulo in enumerate(angulos):
            dados_rotacionados = []
            for x, _ in mnist_teste:
                dados_rotacionados.append(para_tensor(transforms.functional.rotate(x, angulo)))
            torch.save(ConjuntoDeDados(dados_rotacionados, rotulos), os.path.join(self.dir, "test", "data{}.pkl".format(i)))


class CIFAR10Rotacionado(ParticionadorBase):
    """Rotated CIFAR-10: ângulos 0 e 180 por padrão, normalização `(0.5, 0.5, 0.5)`, no formato do `MNISTRotacionado`."""

    def __init__(self, root, save_dir):
        super().__init__(root, save_dir)
        self.transformacao = transforms.Compose([transforms.ToTensor(), transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])

    def gerar_particoes(self, angulos=(0, 180), fatias=100):
        self.criar_pastas()
        cifar10 = datasets.CIFAR10(self.root, train=True, download=True)
        cid = 0
        for angulo in angulos:
            dados_rotacionados = []
            particao = random_slicing(cifar10, fatias)
            for x, _ in cifar10:
                dados_rotacionados.append(self.transformacao(transforms.functional.rotate(x, angulo)))
            for _, indices in particao.items():
                dados = [dados_rotacionados[i] for i in indices]
                rotulos = [cifar10.targets[i] for i in indices]
                torch.save(ConjuntoDeDados(dados, rotulos), os.path.join(self.dir, "train", "data{}.pkl".format(cid)))
                cid += 1

        cifar10_teste = datasets.CIFAR10(self.root, train=False)
        rotulos = cifar10_teste.targets
        for i, angulo in enumerate(angulos):
            dados_rotacionados = []
            for x, _ in cifar10_teste:
                dados_rotacionados.append(self.transformacao(transforms.functional.rotate(x, angulo)))
            torch.save(ConjuntoDeDados(dados_rotacionados, rotulos), os.path.join(self.dir, "test", "data{}.pkl".format(i)))
