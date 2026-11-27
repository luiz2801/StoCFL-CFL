"""Partições por grupos de classes, com gabarito (`--label_groups 1`): MNIST, CIFAR-10 e CIFAR-100 sem rotação.

O cliente `cid` pertence ao grupo `cid * k // n` e recebe uma fatia IID das amostras de treino das classes do grupo (e,
com `mistura > 0`, uma parte do dataset inteiro). O teste do grupo `g` tem as amostras de teste das classes de `g`.
O formato dos arquivos é o mesmo da rotação. Com `tamanhos` (D-118), cada cliente fica só com `tamanhos[c]` amostras
sorteadas da sua fatia (`reduzir_ao_tamanho`).
"""
import os
import pickle

import numpy as np
import torch
from torchvision import datasets, transforms

from stocfl.dados.conjunto import ConjuntoDeDados
from stocfl.dados.tamanhos import reduzir_ao_tamanho

# os grupos de classes patológicos do artigo do StoCFL, para MNIST e CIFAR-10 (k = 4)
GRUPOS_DE_CLASSES = [[0, 1, 2], [3, 4], [5, 6], [7, 8, 9]]


def fatias_misturadas(indices_por_grupo, n, mistura, rng):
    """Amostras de treino de cada cliente (D-093). Cada amostra é usada uma vez.

    Os `k` grupos têm `n // k` clientes cada. As amostras do grupo `g` são embaralhadas: a fração `1 - mistura` vai em
    fatias IID para os clientes do próprio grupo, e o resto é espalhado por igual entre os `n` clientes. Assim, cada cliente
    fica com ~`1 - mistura` das amostras do próprio grupo mais uma parte `mistura` do dataset inteiro. `mistura = 0` dá
    grupos disjuntos e `mistura = 1` dá clientes IID. Com `mistura = 0` as fatias são as da D-061 e da D-092, bit a bit.
    """
    k = len(indices_por_grupo)
    fatias = [[] for _ in range(n)]
    for g, indices in enumerate(indices_por_grupo):
        indices = np.array(indices)
        rng.shuffle(indices)
        proprias = int(round((1 - mistura) * len(indices)))
        for j, parte in enumerate(np.array_split(indices[:proprias], n // k)):
            fatias[g * (n // k) + j].extend(parte.tolist())
        if mistura > 0:  # clientes em ordem aleatória por grupo: o resto da divisão não vai sempre para os mesmos
            for c, parte in zip(rng.permutation(n), np.array_split(indices[proprias:], n)):
                fatias[c].extend(parte.tolist())
    if mistura > 0:
        for fatia in fatias:  # as amostras próprias vêm primeiro: embaralha a ordem (o treino não embaralha os lotes)
            rng.shuffle(fatia)
    return fatias


def _criar_pastas(pasta):
    for tipo in ("train", "test"):
        os.makedirs(os.path.join(pasta, tipo), exist_ok=True)


def gerar_particoes_mnist(raiz, pasta, n, seed, mistura=0.0, tamanhos=None):
    """MNIST sem rotação nos 4 grupos de `GRUPOS_DE_CLASSES` (D-061)."""
    rng = np.random.RandomState(seed)
    para_tensor = transforms.ToTensor()
    _criar_pastas(pasta)
    mnist = datasets.MNIST(raiz, train=True, download=True)
    rotulos = mnist.targets.numpy()
    fatias = fatias_misturadas([np.where(np.isin(rotulos, classes))[0] for classes in GRUPOS_DE_CLASSES], n, mistura, rng)
    if tamanhos is not None:
        fatias = reduzir_ao_tamanho(fatias, tamanhos, seed)
    for cid, parte in enumerate(fatias):
        torch.save(ConjuntoDeDados([para_tensor(mnist[i][0]) for i in parte], [int(rotulos[i]) for i in parte]),
                   os.path.join(pasta, "train", "data{}.pkl".format(cid)))
    mnist_teste = datasets.MNIST(raiz, train=False)
    rotulos_de_teste = mnist_teste.targets.numpy()
    for g, classes in enumerate(GRUPOS_DE_CLASSES):
        indices = np.where(np.isin(rotulos_de_teste, classes))[0]
        torch.save(ConjuntoDeDados([para_tensor(mnist_teste[i][0]) for i in indices], [int(rotulos_de_teste[i]) for i in indices]),
                   os.path.join(pasta, "test", "data{}.pkl".format(g)))


def gerar_particoes_cifar10(raiz, pasta, n, seed, mistura=0.0, tamanhos=None):
    """CIFAR-10 sem rotação nos mesmos 4 grupos do MNIST, com `k = 4` (D-095). Normalização do `CIFAR10Rotacionado`."""
    normalizar = transforms.Compose([transforms.ToTensor(), transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])
    rng = np.random.RandomState(seed)
    _criar_pastas(pasta)
    treino = datasets.CIFAR10(raiz, train=True, download=True)
    rotulos = np.array(treino.targets)
    fatias = fatias_misturadas([np.where(np.isin(rotulos, classes))[0] for classes in GRUPOS_DE_CLASSES], n, mistura, rng)
    if tamanhos is not None:
        fatias = reduzir_ao_tamanho(fatias, tamanhos, seed)
    for cid, parte in enumerate(fatias):
        torch.save(ConjuntoDeDados([normalizar(treino[i][0]) for i in parte], [int(rotulos[i]) for i in parte]),
                   os.path.join(pasta, "train", "data{}.pkl".format(cid)))
    teste = datasets.CIFAR10(raiz, train=False)
    rotulos_de_teste = np.array(teste.targets)
    for g, classes in enumerate(GRUPOS_DE_CLASSES):
        indices = np.where(np.isin(rotulos_de_teste, classes))[0]
        torch.save(ConjuntoDeDados([normalizar(teste[i][0]) for i in indices], [int(rotulos_de_teste[i]) for i in indices]),
                   os.path.join(pasta, "test", "data{}.pkl".format(g)))


def gerar_particoes_cifar100(raiz, pasta, n, k, seed, mistura=0.0, tamanhos=None):
    """CIFAR-100 por grupos de superclasses (D-092), o análogo do MNIST em grupos de classes.

    As 20 superclasses (rótulos grossos) viram `k` blocos contíguos de `20 // k` superclasses; cada bloco é um grupo.
    """
    normalizar = transforms.Compose([transforms.ToTensor(), transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))])
    rng = np.random.RandomState(seed)
    _criar_pastas(pasta)
    for tipo, treino in (("train", True), ("test", False)):
        dados = datasets.CIFAR100(raiz, train=treino, download=True)
        with open(os.path.join(raiz, "cifar-100-python", tipo), "rb") as f:
            grossos = np.array(pickle.load(f, encoding="latin1")["coarse_labels"])  # mesma ordem de dados.targets
        grupo = grossos // (20 // k)
        if treino:
            fatias = fatias_misturadas([np.where(grupo == g)[0] for g in range(k)], n, mistura, rng)
            if tamanhos is not None:
                fatias = reduzir_ao_tamanho(fatias, tamanhos, seed)
            for cid, parte in enumerate(fatias):
                torch.save(ConjuntoDeDados([normalizar(dados[i][0]) for i in parte], [int(dados.targets[i]) for i in parte]),
                           os.path.join(pasta, "train", "data{}.pkl".format(cid)))
        else:
            for g in range(k):
                indices = np.where(grupo == g)[0]
                torch.save(ConjuntoDeDados([normalizar(dados[i][0]) for i in indices], [int(dados.targets[i]) for i in indices]),
                           os.path.join(pasta, "test", "data{}.pkl".format(g)))
