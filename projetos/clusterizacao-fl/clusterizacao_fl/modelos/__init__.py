"""Modelos de cada dataset.

A ordem em que as camadas são criadas no `__init__` define a inicialização dos pesos para uma mesma semente: não a mude.
"""
from clusterizacao_fl.modelos.cnn import CNNCifar10, CNNCifar100
from clusterizacao_fl.modelos.linear import MLPMnist

# modelo de cada valor de `--dataset`
MODELO_POR_DATASET = {"mnist": MLPMnist, "cifar": CNNCifar10, "cifar100": CNNCifar100}
