"""Memória limitada dos clientes (`--memoria_kib`, D-118): o orçamento de imagens e a amostra de cada rodada.

A memória para as imagens de treino é o único gargalo do cliente; o resto (computação, armazenamento, modelo) é ilimitado.
O cliente guarda o dataset inteiro e, a cada rodada, carrega uma única amostra que cabe em
`memoria_kib * 1024 * fracao_memoria` bytes, com as imagens contadas em uint8 e sem o rótulo. Sem torch, então testa-se
sem GPU.
"""
import random

# bytes de uma imagem em uint8, como o dispositivo a guardaria (o pipeline guarda float32, 4 vezes mais)
BYTES_POR_IMAGEM = {"mnist": 28 * 28, "cifar": 32 * 32 * 3, "cifar100": 32 * 32 * 3}


def orcamento_em_bytes(memoria_kib, fracao_memoria):
    """Bytes de imagens que cabem na memória do cliente: `520 KiB * 0.5 = 266.240 B`."""
    return int(memoria_kib * 1024 * fracao_memoria)


def limite_de_imagens(dataset, memoria_kib, fracao_memoria):
    """Quantas imagens do `dataset` cabem no orçamento (339 no MNIST e 86 no CIFAR com 520 KiB e 0.5)."""
    return orcamento_em_bytes(memoria_kib, fracao_memoria) // BYTES_POR_IMAGEM[dataset]


def sortear_amostra(n, limite, seed, rodada, cliente):
    """Índices da amostra do `cliente` na `rodada`: `min(n, limite)` posições do seu dataset, sem reposição.

    O gerador é próprio e semeado por `(seed, rodada, cliente)`: o resultado não depende da ordem em que os clientes
    treinam nem consome o gerador global, e uma execução retomada sorteia o mesmo. Os índices voltam em ordem crescente,
    a do arquivo do cliente: com `limite >= n` a amostra é o dataset inteiro, na ordem de sempre, e o treino fica igual
    ao sem limite.
    """
    if n <= limite:
        return list(range(n))
    rng = random.Random("amostra-{}-{}-{}".format(seed, rodada, cliente))
    return sorted(rng.sample(range(n), limite))
