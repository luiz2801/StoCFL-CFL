"""Caminhos usados pelo projeto: um lugar só, que não depende do diretório de trabalho.

Os dados brutos, as partições dos clientes e os logs das execuções ficam em `projetos/StoCFL/` (D-103), fora do
código, porque ocupam centenas de GB e porque os orquestradores e as máquinas remotas usam esses caminhos.

Para guardar em outro lugar, defina as variáveis de ambiente `CLUSTERIZACAO_FL_DADOS` e `CLUSTERIZACAO_FL_LOGS`.
"""
import os
from pathlib import Path

# projetos/clusterizacao-fl/ (esta pasta é projetos/clusterizacao-fl/clusterizacao_fl/)
RAIZ_DO_PROJETO = Path(__file__).resolve().parents[1]
# raiz do repositório git (cfl_stocfl/)
RAIZ_DO_REPOSITORIO = RAIZ_DO_PROJETO.parents[1]
# projetos/StoCFL/: dados, logs e notebooks dos estudos
DIR_ESTUDOS = RAIZ_DO_REPOSITORIO / "projetos" / "StoCFL"

DIR_DADOS = Path(os.environ.get("CLUSTERIZACAO_FL_DADOS", DIR_ESTUDOS / "datasets"))
DIR_LOGS = Path(os.environ.get("CLUSTERIZACAO_FL_LOGS", DIR_ESTUDOS / "logs"))


def dir_dados_brutos(dataset):
    """Pasta do dataset original que o torchvision baixa (`datasets/mnist/`, `datasets/cifar/`, `datasets/cifar100/`).

    Termina em "/" como o caminho antigo (`./datasets/mnist/`), porque vai para o `args.root` registrado no log.
    """
    return "{}/".format(DIR_DADOS / dataset)


def dir_particoes(dataset, n, seed, sufixo_k):
    """Pasta com a partição dos dados entre os `n` clientes (`datasets/rotated_<dataset>_<n>_<seed><sufixo>/`).

    `sufixo_k` é o texto que `sufixo_do_cenario` devolve (`_k8`, `_a0.5`, `_lg`, `_m0.5`...).
    """
    return "{}/".format(DIR_DADOS / "rotated_{}_{}_{}{}".format(dataset, n, seed, sufixo_k))


def dir_da_execucao(nome):
    """Pasta de logs de uma execução (`logs/<nome>/`); o nome é montado em `pipeline.nome_da_pasta_de_logs`."""
    return str(DIR_LOGS / nome)
