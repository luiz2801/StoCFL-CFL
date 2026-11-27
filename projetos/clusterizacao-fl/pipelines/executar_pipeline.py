"""Ponto de entrada: roda um dos três cenários (StoCFL, CFL ou StoCFL + CFL tardio) e grava os logs da execução.

Exemplos (os argumentos são os do script antigo `StoCFL-FCC+CFL-split.py`; ver o README do projeto):

    # StoCFL
    python executar_pipeline.py --cenario stocfl --n 240 --dataset mnist --k 4 --label_groups 1 \\
        --com_round 50 --num_per_round 240 --batch_size 32 --lr 0.04259 --epochs 3 --tau 0.45 --seed 0

    # CFL (exige --eps1 e --eps2)
    python executar_pipeline.py --cenario cfl --eps1 0.0252 --eps2 0.2692 ...

    # StoCFL + CFL tardio (o CFL só a partir da rodada --split_from, 20 por padrão)
    python executar_pipeline.py --cenario stocfl_cfl_tardio --eps1 0.0252 --eps2 0.2692 --split_from 20 ...

Os dados vêm de `datasets/`, na raiz do repositório, e os logs vão para `projetos/StoCFL/logs/` (ver `clusterizacao_fl/caminhos.py`),
qualquer que seja o diretório de onde o script é chamado.
"""
import sys
from pathlib import Path

# o pacote `clusterizacao_fl` fica na pasta acima desta
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from clusterizacao_fl.argumentos import ler_argumentos  # noqa: E402
from clusterizacao_fl.pipeline import executar_pipeline  # noqa: E402

if __name__ == "__main__":
    executar_pipeline(ler_argumentos())
