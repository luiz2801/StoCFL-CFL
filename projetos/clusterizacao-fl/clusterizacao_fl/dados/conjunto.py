"""Conjunto de dados de um cliente e leitura dos arquivos `.pkl` das partições."""
import os
import pickle

import torch
import torch.utils.data as utilitarios_de_dados
from torch.utils.data import DataLoader


class ConjuntoDeDados(utilitarios_de_dados.Dataset):
    """Pares `(x, y)` em memória: os dados de um cliente, ou um conjunto de teste."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __len__(self):
        return len(self.y)

    def __getitem__(self, indice):
        return self.x[indice], self.y[indice]


class _DesempacotadorCompativel(pickle.Unpickler):
    """Lê também os arquivos gravados antes da reorganização (D-103).

    As partições em `datasets/` foram gravadas com a classe no módulo `datasets` e com o nome `BaseDataset`. O
    `torch.load` procura a classe por esse nome, que não existe mais, então ele é redirecionado para `ConjuntoDeDados`.
    """

    def find_class(self, modulo, nome):
        if modulo == "datasets" and nome == "BaseDataset":
            return ConjuntoDeDados
        return super().find_class(modulo, nome)


class _PickleCompativel:
    """Faz o papel do módulo `pickle` no argumento `pickle_module` do `torch.load`."""

    Unpickler = _DesempacotadorCompativel
    load = staticmethod(pickle.load)
    dumps = staticmethod(pickle.dumps)
    dump = staticmethod(pickle.dump)
    UnpicklingError = pickle.UnpicklingError
    HIGHEST_PROTOCOL = pickle.HIGHEST_PROTOCOL
    DEFAULT_PROTOCOL = pickle.DEFAULT_PROTOCOL


class ParticionadorBase:
    """Lê as partições de uma pasta `save_dir` (`train/data<cid>.pkl` por cliente e `test/data<grupo>.pkl` por grupo).

    As classes que geram as partições (rotação, Dirichlet, grupos de rótulos) herdam esta e só acrescentam a geração.
    """

    def __init__(self, root, save_dir):
        self.root = os.path.expanduser(root)  # onde o torchvision guarda o dataset original
        self.dir = save_dir  # onde ficam as partições dos clientes

    def criar_pastas(self):
        os.makedirs(os.path.join(self.dir, "train"), exist_ok=True)
        os.makedirs(os.path.join(self.dir, "test"), exist_ok=True)

    def carregar_conjunto(self, id, tipo="train"):
        """Lê do disco o conjunto do cliente `id` (`tipo = "train"`) ou do grupo `id` (`tipo = "test"`)."""
        return torch.load(os.path.join(self.dir, tipo, "data{}.pkl".format(id)), weights_only=False,
                          pickle_module=_PickleCompativel)

    def carregar_lotes(self, id, tamanho_do_lote=None, tipo="train"):
        """`DataLoader` sem embaralhar; `tamanho_do_lote=None` é um lote com o conjunto inteiro."""
        conjunto = self.carregar_conjunto(id, tipo)
        tamanho_do_lote = len(conjunto) if tamanho_do_lote is None else tamanho_do_lote
        return DataLoader(conjunto, batch_size=tamanho_do_lote)
