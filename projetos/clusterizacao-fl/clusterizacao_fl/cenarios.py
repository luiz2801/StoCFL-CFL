"""Os três cenários do projeto e as flags internas que cada um fixa (D-098, D-103).

Os três usam o mesmo servidor e o mesmo treino; mudam só quatro flags:

| cenário             | --split | --stocfl | --after_split | --split_from |
|---------------------|---------|----------|---------------|--------------|
| stocfl              | 0       | 1        | none          | 0            |
| cfl                 | 1       | 0        | none          | 0            |
| stocfl_cfl_tardio   | 1       | 1        | reanchor      | 20           |

  - `stocfl`: o StoCFL sozinho, sem divisão (as flags de divisão ficam desligadas);
  - `cfl`: o CFL sozinho (D-097): todos os clientes começam num cluster, o StoCFL nunca funde e todo cluster com 2+
    membros é candidato à divisão;
  - `stocfl_cfl_tardio`: o StoCFL agrupa sozinho nas rodadas 0 a R - 1 e, a partir da rodada R, o CFL pode dividir os
    clusters com algum par de `Psi` de cosseno `<= tau`, com `reanchor` (D-098; R = 20).

Valores marcados com `*` abaixo podem ser mudados na linha de comando; os outros são fixos do cenário.
"""

CENARIOS = {
    "stocfl": {"split": 0, "stocfl": 1, "after_split": "none", "split_from": 0},
    "cfl": {"split": 1, "stocfl": 0, "after_split": "none", "split_from": 0},
    "stocfl_cfl_tardio": {"split": 1, "stocfl": 1, "after_split": "reanchor", "split_from": 20},
}

# flags que o usuário pode mudar mesmo escolhendo o cenário (`*`): a variante depois da divisão e a rodada em que o CFL liga
FLAGS_AJUSTAVEIS = {"stocfl": set(), "cfl": set(), "stocfl_cfl_tardio": {"after_split", "split_from"}}


def aplicar_cenario(args):
    """Preenche `--split`, `--stocfl`, `--after_split` e `--split_from` com os valores do cenário.

    Uma flag dada na linha de comando só vale se o cenário a deixa ajustável; se ela contradiz o cenário, levanta
    `ValueError` com a explicação. Devolve `args`, com as quatro flags preenchidas.
    """
    for flag, valor in CENARIOS[args.cenario].items():
        dado = getattr(args, flag)
        if dado is None or dado == valor:
            setattr(args, flag, valor)
        elif flag not in FLAGS_AJUSTAVEIS[args.cenario]:
            raise ValueError("--{} {} contradiz o cenário '{}', que fixa --{} {}".format(flag, dado, args.cenario, flag, valor))
    return args
