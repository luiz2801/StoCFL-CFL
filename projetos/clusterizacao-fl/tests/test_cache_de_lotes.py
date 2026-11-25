import os
import shutil
import tempfile
import unittest
from types import SimpleNamespace

import torch

from clusterizacao_fl.dados import ConjuntoDeDados
from clusterizacao_fl.modelos import MLPMnist
from clusterizacao_fl.treino import TreinadorClientes


class TestCacheDeLotesDoTreinador(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        save_dir = os.path.join(self.dir, "data")
        for tipo in ("train", "test"):
            os.makedirs(os.path.join(save_dir, tipo))
        args = SimpleNamespace(dataset="mnist", root=self.dir, save_dir=save_dir, n=2, lr=0.1)
        self.treinador = TreinadorClientes(MLPMnist(), args, cuda=False)
        torch.manual_seed(0)
        for cid in range(2):
            conjunto = ConjuntoDeDados([torch.rand(1, 28, 28) for _ in range(7)], [int(y) for y in torch.randint(0, 10, (7,))])
            torch.save(conjunto, os.path.join(save_dir, "train", "data{}.pkl".format(cid)))
        torch.save(ConjuntoDeDados([torch.rand(1, 28, 28) for _ in range(5)], torch.randint(0, 10, (5,))), os.path.join(save_dir, "test", "data0.pkl"))

    def tearDown(self):
        shutil.rmtree(self.dir)

    def assert_mesmos_lotes(self, a, b):
        self.assertEqual(len(a), len(b))
        for (xa, ya), (xb, yb) in zip(a, b):
            self.assertTrue(torch.equal(xa, xb))
            self.assertTrue(torch.equal(ya, yb))

    def test_mesmos_lotes_que_o_data_loader(self):
        for tamanho_do_lote in (None, 3):
            for cid in range(2):
                self.assert_mesmos_lotes(self.treinador.obter_lotes(cid, tamanho_do_lote), list(self.treinador.dados.carregar_lotes(cid, tamanho_do_lote)))
        self.assert_mesmos_lotes(self.treinador.obter_lotes_de_teste(0), list(self.treinador.dados.carregar_lotes(0, tamanho_do_lote=4096, tipo="test")))
        self.assertEqual([len(x) for x, _ in self.treinador.obter_lotes(0, 3)], [3, 3, 1])

    def test_le_o_disco_uma_vez(self):
        primeiro = self.treinador.obter_lotes(0, None)
        teste = self.treinador.obter_lotes_de_teste(0)
        shutil.rmtree(os.path.join(self.treinador.dados.dir, "train"))
        shutil.rmtree(os.path.join(self.treinador.dados.dir, "test"))
        self.assertIs(self.treinador.obter_lotes(0, None), primeiro)
        self.assertIs(self.treinador.obter_lotes_de_teste(0), teste)
        # um cliente que nunca foi lido não está no cache
        with self.assertRaises(FileNotFoundError):
            self.treinador.obter_lotes(1, None)

    def test_chaves_separadas_por_lote_e_tipo(self):
        self.treinador.obter_lotes(0, None)
        self.treinador.obter_lotes(0, 3)
        self.treinador.obter_lotes_de_teste(0)
        self.assertEqual(set(self.treinador.lotes_em_memoria), {(0, None, "train"), (0, 3, "train"), (0, 4096, "test")})


class TestLeituraDeParticoesAntigas(unittest.TestCase):
    """Os .pkl de datasets/ foram gravados com a classe `datasets.BaseDataset` (antes da D-103) e continuam legíveis."""

    def test_le_um_arquivo_gravado_com_o_nome_antigo(self):
        import sys
        import types

        from clusterizacao_fl.dados import ParticionadorBase

        pasta = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(pasta, "train"))
            # reproduz o arquivo antigo: a classe vivia no módulo `datasets`, com o nome `BaseDataset`
            modulo_antigo = types.ModuleType("datasets")
            classe_antiga = type("BaseDataset", (ConjuntoDeDados,), {"__module__": "datasets"})
            modulo_antigo.BaseDataset = classe_antiga
            sys.modules["datasets"] = modulo_antigo
            try:
                with open(os.path.join(pasta, "train", "data0.pkl"), "wb") as f:
                    torch.save(classe_antiga([torch.ones(1, 2, 2)], [3]), f)
            finally:
                del sys.modules["datasets"]
            conjunto = ParticionadorBase(pasta, pasta).carregar_conjunto(0)
            self.assertIsInstance(conjunto, ConjuntoDeDados)
            self.assertEqual(len(conjunto), 1)
            self.assertEqual(conjunto[0][1], 3)
        finally:
            shutil.rmtree(pasta)


if __name__ == "__main__":
    unittest.main()
