"""Similaridade de cosseno entre os `Psi` e entre os centros dos clusters (Eq. 2 do artigo do StoCFL)."""
import torch


def cosseno(a, b):
    """Cosseno entre dois vetores 1-D (eps = 1e-6). É a métrica de similaridade do StoCFL."""
    return torch.nn.CosineSimilarity(dim=0, eps=1e-6)(a, b).item()


def matriz_de_cossenos(vetores):
    """Matriz triangular superior (lista de listas, zeros fora dela) do cosseno de cada par, em float32 na CPU.

    É o caminho do servidor sem `--gpu_server`; com ele, `matriz_de_cossenos_em_bloco` faz o mesmo em float64.
    """
    n = len(vetores)
    matriz = [[0 for _ in range(n)] for _ in range(n)]
    for i, a in enumerate(vetores):
        for j in range(i + 1, n):
            matriz[i][j] = cosseno(a, vetores[j])
    return matriz


def matriz_de_cossenos_em_bloco(vetores):
    """Matriz completa (numpy, float64) dos cossenos entre todos os pares, num só produto de matrizes.

    Roda no dispositivo dos vetores (a GPU com `--gpu_server 1`); o resultado volta para a CPU.
    """
    X = torch.stack(vetores).double()
    X = X / X.norm(dim=1, keepdim=True)
    return (X @ X.T).cpu().numpy()


def centro_do_cluster(psi, membros):
    """Centro do cluster: média dos `Psi` de **todos** os membros, e não só dos sorteados na rodada (Eq. 2)."""
    return sum(psi[i] for i in membros) / len(membros)


def ordenar_pares(matriz, ids_dos_clusters, decrescente=True):
    """Converte a matriz triangular em `{"a,b": similaridade}`, com os **ids de cluster**, e ordena as chaves.

    Devolve `(chaves_ordenadas, similaridades)`. A posição `i` da matriz é o cluster `ids_dos_clusters[i]`.
    """
    similaridades = {}
    for i in range(len(matriz)):
        for j in range(i + 1, len(matriz)):
            similaridades["{},{}".format(ids_dos_clusters[i], ids_dos_clusters[j])] = matriz[i][j]
    chaves = sorted(similaridades, key=similaridades.__getitem__, reverse=decrescente)
    return chaves, similaridades
