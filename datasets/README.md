# datasets

Pasta de dados na **raiz do repositório** (D-116), usada pelo StoCFL, pelo CFL isolado e pelo StoCFL + CFL tardio (`projetos/clusterizacao-fl/`, D-103), pelos notebooks de `projetos/StoCFL/notebooks/` e pelo CFL original (`projetos/clustered-federated-learning/`, que baixa o EMNIST aqui). Só este README é versionado: os datasets e as partições são baixados pelo `torchvision` ou gerados pelo código na primeira execução, e o git ignora o resto. O caminho muda pela variável de ambiente `CLUSTERIZACAO_FL_DADOS` (só para o pipeline).

## Conteúdo

| Caminho | Descrição |
|---|---|
| [femnist/](femnist/README.md) | Notebook de estatísticas do FEMNIST e README com a descrição do dataset. Sobra de antes da D-103: o FEMNIST foi removido do código. |

## Onde os dados são gerados

| Dataset | Caminho | Como é gerado |
|---|---|---|
| MNIST | `datasets/mnist/` | `torchvision.datasets.MNIST(..., download=True)`, feito à mão antes da primeira execução (ver [guia, seção 4.11](../docs/guia.md)). |
| EMNIST (CFL original) | `datasets/emnist/` | `torchvision.datasets.EMNIST(..., download=True)`, no notebook `clustered_federated_learning.ipynb`, na primeira execução. |
| Rotated MNIST / Rotated CIFAR-10 e as outras partições | `datasets/rotated_{dataset}_{n}_{seed}[_k{k}][_a{α}][_lg][_m{q}]/` | `pipelines/executar_pipeline.py --process 1`. Execuções seguintes com os mesmos parâmetros usam `--process 0`. |

