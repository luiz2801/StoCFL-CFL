"""Clientes desbalanceados (`--tam_min`, `--tam_max`, D-118): cada cliente fica com `n_i ~ U{tam_min, ..., tam_max}` amostras.

Os tamanhos são tirados da fatia que a partição (Dirichlet ou grupos de rótulos) dá a cada cliente, então a distribuição
de rótulos dele se mantém. Os geradores são próprios: o global não é consumido, e sem as flags a partição não muda.
"""
import random


def sortear_tamanhos(n, tam_min, tam_max, seed):
    """O tamanho `n_i` de cada um dos `n` clientes, uniforme e inteiro em `[tam_min, tam_max]`."""
    rng = random.Random("tamanhos-{}".format(seed))
    return [rng.randint(tam_min, tam_max) for _ in range(n)]


def reduzir_ao_tamanho(fatias, tamanhos, seed):
    """Sorteia `tamanhos[c]` amostras da fatia de cada cliente `c`, na ordem em que estavam na fatia.

    `fatias` é uma lista ou um dicionário `{cliente: índices}`; devolve o mesmo tipo. Levanta `ValueError` se a fatia de
    algum cliente tiver menos amostras que o tamanho pedido (diminua `--tam_max` ou `--n`).
    """
    rng = random.Random("reduzir-{}".format(seed))
    clientes = range(len(fatias)) if isinstance(fatias, list) else sorted(fatias)
    reduzidas = {}
    for c in clientes:
        fatia = list(fatias[c])
        if len(fatia) < tamanhos[c]:
            raise ValueError("o cliente {} tem só {} amostras na partição e precisaria de {}: diminua --tam_max ou --n".format(
                c, len(fatia), tamanhos[c]))
        reduzidas[c] = [fatia[i] for i in sorted(rng.sample(range(len(fatia)), tamanhos[c]))]
    return [reduzidas[c] for c in clientes] if isinstance(fatias, list) else reduzidas
