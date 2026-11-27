import contextlib
import io
import os
import random
import shutil
import tempfile
import unittest
from copy import deepcopy
from types import SimpleNamespace

import torch
from fedlab.utils import Aggregators, SerializationTool

from stocfl.argumentos import ler_argumentos
from stocfl.dados import ConjuntoDeDados
from stocfl.dados.tamanhos import reduzir_ao_tamanho, sortear_tamanhos
from stocfl.memoria import limite_de_imagens, orcamento_em_bytes, sortear_amostra
from stocfl.modelos import MLPMnist
from stocfl.pipeline import nome_da_pasta_de_logs, sufixo_do_cenario
from stocfl.treino import TreinadorClientes, calcular_psi

DIRICHLET = ["--cenario", "stocfl", "--n", "240", "--dataset", "mnist", "--k", "1", "--dirichlet_alpha", "0.5",
             "--com_round", "5", "--num_per_round", "24", "--tau", "0.45", "--seed", "0"]


class TestOrcamentoEAmostra(unittest.TestCase):
    def test_orcamento_de_520_kib_pela_metade(self):
        self.assertEqual(orcamento_em_bytes(520, 0.5), 266240)
        self.assertEqual(limite_de_imagens("mnist", 520, 0.5), 339)
        self.assertEqual(limite_de_imagens("cifar", 520, 0.5), 86)
        self.assertEqual(limite_de_imagens("cifar100", 520, 0.5), 86)

    def test_cliente_que_cabe_inteiro_usa_o_dataset_todo_na_ordem(self):
        self.assertEqual(sortear_amostra(50, 339, 0, 3, 7), list(range(50)))
        self.assertEqual(sortear_amostra(339, 339, 0, 3, 7), list(range(339)))

    def test_amostra_sem_reposicao_crescente_e_no_limite(self):
        indices = sortear_amostra(700, 339, 0, 3, 7)
        self.assertEqual(len(indices), 339)
        self.assertEqual(indices, sorted(set(indices)))
        self.assertTrue(all(0 <= i < 700 for i in indices))

    def test_mesma_seed_rodada_e_cliente_mesma_amostra(self):
        self.assertEqual(sortear_amostra(700, 339, 0, 3, 7), sortear_amostra(700, 339, 0, 3, 7))
        for outra in ((1, 3, 7), (0, 4, 7), (0, 3, 8)):
            self.assertNotEqual(sortear_amostra(700, 339, 0, 3, 7), sortear_amostra(700, 339, *outra))

    def test_nao_consome_o_gerador_global(self):
        random.seed(5)
        esperado = random.random()
        random.seed(5)
        sortear_amostra(700, 339, 0, 3, 7)
        sortear_tamanhos(10, 1, 5, 0)
        reduzir_ao_tamanho([list(range(10))], [3], 0)
        self.assertEqual(random.random(), esperado)


class TestTamanhos(unittest.TestCase):
    def test_tamanhos_uniformes_no_intervalo_e_deterministicos(self):
        tamanhos = sortear_tamanhos(2000, 100, 700, 0)
        self.assertTrue(all(100 <= t <= 700 for t in tamanhos))
        self.assertEqual((min(tamanhos), max(tamanhos)), (100, 700))
        self.assertEqual(tamanhos, sortear_tamanhos(2000, 100, 700, 0))
        self.assertNotEqual(tamanhos, sortear_tamanhos(2000, 100, 700, 1))

    def test_reduzir_tira_da_propria_fatia_e_mantem_a_ordem(self):
        fatias = [[9, 3, 7, 1, 5], [20, 21, 22]]
        reduzidas = reduzir_ao_tamanho(fatias, [3, 3], 0)
        self.assertEqual([len(f) for f in reduzidas], [3, 3])
        self.assertEqual(reduzidas[1], [20, 21, 22])
        self.assertTrue(set(reduzidas[0]) <= set(fatias[0]))
        posicoes = [fatias[0].index(i) for i in reduzidas[0]]
        self.assertEqual(posicoes, sorted(posicoes))

    def test_reduzir_aceita_o_dicionario_do_dirichlet(self):
        reduzidas = reduzir_ao_tamanho({0: [4, 5, 6], 1: [7, 8]}, [2, 1], 0)
        self.assertEqual(sorted(reduzidas), [0, 1])
        self.assertEqual([len(reduzidas[0]), len(reduzidas[1])], [2, 1])

    def test_fatia_menor_que_o_tamanho_e_um_erro(self):
        with self.assertRaises(ValueError):
            reduzir_ao_tamanho([[1, 2]], [3], 0)


class TestTreinoComMemoria(unittest.TestCase):
    """O treinador com 7 e 4 imagens por cliente; 4 KiB pela metade cabem 2 imagens do MNIST."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.save_dir = os.path.join(self.dir, "data")
        for tipo in ("train", "test"):
            os.makedirs(os.path.join(self.save_dir, tipo))
        torch.manual_seed(0)
        for cid, tamanho in enumerate((7, 4)):
            conjunto = ConjuntoDeDados([torch.rand(1, 28, 28) for _ in range(tamanho)], [int(y) for y in torch.randint(0, 10, (tamanho,))])
            torch.save(conjunto, os.path.join(self.save_dir, "train", "data{}.pkl".format(cid)))
        self.modelo = MLPMnist(h1=16)
        self.pesos = SerializationTool.serialize_model(self.modelo)

    def tearDown(self):
        shutil.rmtree(self.dir)

    def treinador(self, memoria_kib=None, psi_dados="inteiro"):
        args = SimpleNamespace(dataset="mnist", root=self.dir, save_dir=self.save_dir, n=2, lr=0.1, batch_size=3, epochs=2,
                               mu=0.05, obbs=None, seed=0, memoria_kib=memoria_kib, fracao_memoria=0.5, psi_dados=psi_dados)
        return TreinadorClientes(deepcopy(self.modelo), args, cuda=False)

    def treinar(self, treinador, rodada=0):
        with contextlib.redirect_stderr(io.StringIO()):  # barras do tqdm
            return treinador.treinar([0, 1], [self.pesos, self.pesos], self.pesos, rodada)

    def test_sem_limite_treina_no_dataset_inteiro(self):
        treinador = self.treinador()
        self.assertIsNone(treinador.limite)
        _, _, amostras = self.treinar(treinador)
        self.assertEqual(amostras, [7, 4])
        self.assertEqual(treinador.amostras_da_rodada, {})

    def test_limite_que_cabe_tudo_da_o_mesmo_treino_bit_a_bit(self):
        sem, com = self.treinar(self.treinador()), self.treinar(self.treinador(memoria_kib=520))
        for a, b in zip(sem[0] + sem[1], com[0] + com[1]):
            self.assertTrue(torch.equal(a, b))
        self.assertEqual(sem[2], com[2])

    def test_limite_pequeno_treina_numa_amostra_por_rodada(self):
        treinador = self.treinador(memoria_kib=4)
        self.assertEqual(treinador.limite, 2)
        _, _, amostras = self.treinar(treinador, rodada=3)
        self.assertEqual(amostras, [2, 2])
        self.assertEqual(treinador.amostras_da_rodada, {0: sortear_amostra(7, 2, 0, 3, 0), 1: sortear_amostra(4, 2, 0, 3, 1)})
        lotes, indices = treinador.amostrar_da_rodada(0, 3)
        conjunto = treinador.obter_conjunto(0)
        self.assertTrue(torch.equal(lotes[0][0], torch.stack([conjunto[i][0] for i in indices])))

    def test_os_dois_treinos_usam_a_mesma_amostra(self):
        treinador = self.treinador(memoria_kib=4)
        modelos, globais, _ = self.treinar(treinador, rodada=3)
        lotes, _ = treinador.amostrar_da_rodada(0, 3)
        self.assertTrue(torch.equal(globais[0], treinador._treinar_sozinho(self.pesos, lotes)))
        self.assertTrue(torch.equal(modelos[0], treinador._treinar_com_termo_proximal(self.pesos, self.pesos, lotes)))

    def test_psi_no_dataset_inteiro_em_lotes_que_cabem(self):
        sem = self.treinador().observar([0, 1], self.pesos)
        com = self.treinador(memoria_kib=4).observar([0, 1], self.pesos, rodada=0)
        for a, b in zip(sem, com):
            self.assertTrue(torch.allclose(a, b, atol=1e-6))

    def test_psi_na_amostra_da_rodada(self):
        treinador = self.treinador(memoria_kib=4, psi_dados="amostra")
        psi = treinador.observar([0], self.pesos, rodada=3)[0]
        lotes, _ = treinador.amostrar_da_rodada(0, 3)
        self.assertTrue(torch.equal(psi, calcular_psi(treinador, self.pesos, lotes)))
        self.assertFalse(torch.allclose(psi, self.treinador().observar([0], self.pesos)[0], atol=1e-3))


class TestFedAvgPonderado(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(0)
        self.modelos = [torch.rand(1000) for _ in range(7)]

    def test_clientes_do_mesmo_tamanho_dao_o_fedavg_de_antes_bit_a_bit(self):
        for tamanho in (1, 250, 311, 30000):
            pesos = torch.tensor([tamanho] * 7, dtype=torch.float32)
            self.assertTrue(torch.equal(Aggregators.fedavg_aggregate(self.modelos, pesos), Aggregators.fedavg_aggregate(self.modelos)))

    def test_pondera_pelo_numero_de_imagens(self):
        amostras = [339, 51, 339, 120, 7, 339, 200]
        esperado = sum(m * a for m, a in zip(self.modelos, amostras)) / sum(amostras)
        obtido = Aggregators.fedavg_aggregate(self.modelos, torch.tensor(amostras, dtype=torch.float32))
        self.assertTrue(torch.allclose(obtido, esperado, atol=1e-6))


class TestArgumentos(unittest.TestCase):
    def ler(self, *extra):
        return ler_argumentos([*DIRICHLET, *extra])

    def recusa(self, argv):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            ler_argumentos(argv)

    def test_padrao_sem_limite_e_sem_tamanhos(self):
        args = self.ler()
        self.assertEqual((args.tam_min, args.tam_max, args.memoria_kib, args.fracao_memoria, args.psi_dados, args.fedavg_ponderado),
                         (None, None, None, 0.5, "inteiro", 0))

    def test_fedavg_ponderado_por_padrao_so_com_memoria(self):
        self.assertEqual(self.ler("--memoria_kib", "520").fedavg_ponderado, 1)
        self.assertEqual(self.ler("--memoria_kib", "520", "--fedavg_ponderado", "0").fedavg_ponderado, 0)
        self.assertEqual(self.ler("--fedavg_ponderado", "1").fedavg_ponderado, 1)

    def test_fedavg_fora_do_padrao_aparece_no_nome_da_pasta(self):
        for extra, marca in ((["--fedavg_ponderado", "1"], "-a0.5-fedavgpond-tau"),
                             (["--memoria_kib", "520", "--fedavg_ponderado", "0"], "-a0.5-mem520-f0.5-psiinteiro-fedavgiguais-tau"),
                             (["--memoria_kib", "520"], "-a0.5-mem520-f0.5-psiinteiro-tau"), ([], "-a0.5-tau")):
            args = self.ler(*extra)
            args.time_stamp = "T"
            self.assertIn(marca, nome_da_pasta_de_logs(args, sufixo_do_cenario(args)))

    def test_pastas_com_tamanhos_e_memoria(self):
        args = self.ler("--tam_min", "50", "--tam_max", "700", "--memoria_kib", "520", "--psi_dados", "amostra")
        args.time_stamp = "T"
        self.assertEqual(sufixo_do_cenario(args), "_k1_a0.5_u50-700")
        self.assertEqual(nome_da_pasta_de_logs(args, sufixo_do_cenario(args)),
                         "runs-split-rotated-mnist-n240-p24-seed0-lambda0.05-k1-a0.5-u50-700-mem520-f0.5-psiamostra-tau0.45-nosplit-time-T")

    def test_combinacoes_recusadas(self):
        rotacao = ["--cenario", "stocfl", "--n", "8", "--dataset", "mnist", "--com_round", "5", "--num_per_round", "8", "--seed", "0"]
        for argv in ([*DIRICHLET, "--tam_min", "50"], [*DIRICHLET, "--tam_min", "70", "--tam_max", "50"],
                     [*DIRICHLET, "--tam_min", "0", "--tam_max", "50"], [*DIRICHLET, "--psi_dados", "amostra"],
                     [*DIRICHLET, "--memoria_kib", "0"], [*DIRICHLET, "--memoria_kib", "520", "--fracao_memoria", "1.5"],
                     [*DIRICHLET, "--memoria_kib", "1", "--fracao_memoria", "0.5"],
                     [*rotacao, "--tam_min", "50", "--tam_max", "70"], [*rotacao, "--memoria_kib", "520"]):
            self.recusa(argv)


if __name__ == "__main__":
    unittest.main()
