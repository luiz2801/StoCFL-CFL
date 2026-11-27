import contextlib
import io
import unittest
from types import SimpleNamespace

from stocfl.argumentos import ler_argumentos
from stocfl.cenarios import CENARIOS, aplicar_cenario
from stocfl.pipeline import nome_da_pasta_de_logs, sufixo_do_cenario

BASE = ["--n", "240", "--dataset", "mnist", "--k", "4", "--label_groups", "1", "--com_round", "50",
        "--num_per_round", "240", "--tau", "0.45", "--seed", "0"]
CFL = ["--eps1", "0.0252", "--eps2", "0.2692"]


class TestCenarios(unittest.TestCase):
    def flags(self, cenario, *extra):
        args = ler_argumentos(["--cenario", cenario, *BASE, *CFL, *extra])
        return {f: getattr(args, f) for f in ("split", "stocfl", "after_split", "split_from")}

    def test_cada_cenario_fixa_as_flags_do_script_antigo(self):
        for cenario, esperado in CENARIOS.items():
            self.assertEqual(self.flags(cenario), esperado)

    def test_tardio_aceita_mudar_a_rodada_e_a_variante(self):
        flags = self.flags("stocfl_cfl_tardio", "--split_from", "10", "--after_split", "none")
        self.assertEqual((flags["split_from"], flags["after_split"]), (10, "none"))

    def test_flag_que_contradiz_o_cenario_e_recusada(self):
        for cenario, flag in (("stocfl", "--split 1"), ("cfl", "--stocfl 1"), ("stocfl", "--split_from 5"),
                              ("stocfl_cfl_tardio", "--split 0"), ("cfl", "--after_split reanchor")):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                ler_argumentos(["--cenario", cenario, *BASE, *CFL, *flag.split()])

    def test_cenario_e_obrigatorio_e_so_aceita_os_tres(self):
        for argv in (BASE, ["--cenario", "outro", *BASE]):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                ler_argumentos(argv)

    def test_aplicar_cenario_sem_flags_dadas(self):
        args = SimpleNamespace(cenario="cfl", split=None, stocfl=None, after_split=None, split_from=None)
        self.assertEqual(vars(aplicar_cenario(args)), {"cenario": "cfl", **CENARIOS["cfl"]})

    def test_nome_da_pasta_de_logs_tem_a_variante_de_cada_cenario(self):
        esperado = {"stocfl": "-tau0.45-nosplit-time-T", "cfl": "-tau0.45-cflonly-time-T",
                    "stocfl_cfl_tardio": "-tau0.45-split-reanchor-from20-time-T"}
        for cenario, final in esperado.items():
            args = ler_argumentos(["--cenario", cenario, *BASE, *CFL])
            args.time_stamp = "T"
            self.assertEqual(nome_da_pasta_de_logs(args, sufixo_do_cenario(args)),
                             "runs-split-rotated-mnist-n240-p240-seed0-lambda0.05-lg" + final)

    def test_dirichlet_no_cifar10(self):
        base = ["--cenario", "stocfl", "--n", "100", "--dataset", "cifar", "--dirichlet_alpha", "0.5", "--com_round", "5",
                "--num_per_round", "100", "--seed", "0"]
        args = ler_argumentos([*base, "--k", "1"])
        self.assertEqual(sufixo_do_cenario(args), "_k1_a0.5")
        for extra in (["--k", "2"], ["--k", "4", "--label_groups", "1"]):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                ler_argumentos([*base, *extra])

    def test_sufixo_dos_dados(self):
        args = ler_argumentos(["--cenario", "stocfl", "--n", "240", "--dataset", "cifar100", "--k", "20", "--label_groups", "1",
                               "--mix", "0.5", "--com_round", "5", "--num_per_round", "240", "--seed", "0"])
        self.assertEqual(sufixo_do_cenario(args), "_k20_lg_m0.5")


if __name__ == "__main__":
    unittest.main()
