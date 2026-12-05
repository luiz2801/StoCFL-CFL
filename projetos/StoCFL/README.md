# StoCFL

Aprendizado federado com clusterização de clientes, num projeto só e modular. Um ponto de entrada, [pipelines/executar_pipeline.py](pipelines/executar_pipeline.py), roda os três cenários que o repositório estuda:

| `--cenario` | O que roda |
|---|---|
| `stocfl` | O StoCFL (Zeng et al.) sozinho: observa o `Ψ` de cada cliente, funde os clusters com `cos > τ` e treina o modelo global e o de cada cluster. |
| `cfl` | O CFL (Sattler et al.) sozinho (D-097): todos os clientes começam num cluster, nada se funde, e o critério de norma do CFL divide os clusters. |
| `stocfl_cfl_tardio` | O StoCFL agrupa sozinho nas rodadas 0 a R − 1 e, da rodada R em diante, o CFL pode dividir os clusters que o StoCFL encadeou (D-098; R = 20 por padrão). |

> **Origem.** O código parte do repositório de Dun Zeng et al. (artigo *StoCFL*, [arXiv:2303.00897](https://arxiv.org/abs/2303.00897), MIT, [LICENSE](LICENSE)) e foi muito modificado neste repositório: correções para seguir o texto do artigo (guia, seções 4.12 e 4.16), dropout com retorno, partições Dirichlet e por grupos de rótulos, a divisão pelo CFL e, na D-103, a reorganização em pacote com nomes e comentários em português. O código de terceiros que acompanhava o original (FedScale, LEAF) e os scripts de FEMNIST foram removidos (D-103).

## Como rodar

O ambiente é o `.venv` da raiz (ver o [README da raiz](../../README.md#ambiente)). A partir de qualquer pasta:

```bash
PY=../../.venv/bin/python    # a partir de projetos/StoCFL/

# StoCFL: MNIST em 4 grupos de classes, 240 clientes, todos em toda rodada
$PY pipelines/executar_pipeline.py --cenario stocfl \
    --dataset mnist --k 4 --label_groups 1 --n 240 --com_round 50 --num_per_round 240 \
    --batch_size 32 --lr 0.04259 --epochs 3 --mu 0.05 --tau 0.45 --seed 0 --process 1

# CFL: as mesmas flags, mais os limiares do critério (--eps1 e --eps2 são obrigatórios com divisão)
$PY pipelines/executar_pipeline.py --cenario cfl --eps1 0.0252 --eps2 0.2692 \
    --dataset mnist --k 4 --label_groups 1 --n 240 --com_round 50 --num_per_round 240 \
    --batch_size 32 --lr 0.04259 --epochs 3 --mu 0.05 --seed 0

# StoCFL + CFL tardio: o CFL só a partir da rodada --split_from (20 por padrão)
$PY pipelines/executar_pipeline.py --cenario stocfl_cfl_tardio --eps1 0.0252 --eps2 0.2692 --split_from 20 \
    --dataset mnist --k 4 --label_groups 1 --n 240 --com_round 50 --num_per_round 240 \
    --batch_size 32 --lr 0.04259 --epochs 3 --mu 0.05 --tau 0.45 --seed 0
```

`--process 1` gera as partições dos dados na primeira execução de cada combinação de dataset, `n`, seed e `k`; as seguintes usam `--process 0` (o padrão). `--gpu_server 1` deixa os vetores do servidor na GPU (D-066). `python pipelines/executar_pipeline.py --help` lista tudo.

### O que cada cenário fixa

O `--cenario` preenche quatro flags internas, que continuam existindo com os nomes do script antigo (D-103). Dar na linha de comando uma flag que contradiz o cenário é um erro; no `stocfl_cfl_tardio`, só `--after_split` e `--split_from` podem mudar.

| cenário | `--split` | `--stocfl` | `--after_split` | `--split_from` | pasta de logs termina em |
|---|---|---|---|---|---|
| `stocfl` | 0 | 1 | `none` | 0 | `-nosplit-time-...` |
| `cfl` | 1 | 0 | `none` | 0 | `-cflonly-time-...` |
| `stocfl_cfl_tardio` | 1 | 1 | `reanchor` | 20 | `-split-reanchor-from20-time-...` |

Os argumentos do algoritmo, dos dados e do dropout (`--tau`, `--mu`, `--epochs`, `--k`, `--label_groups`, `--mix`, `--dirichlet_alpha`, `--drop`...) e o efeito de cada um estão na seção 4.9 do [guia técnico](../../docs/guia.md). **Os nomes dos argumentos e o das pastas de log não mudaram** em relação ao script antigo: os notebooks, os JSONs e os orquestradores continuam entendendo.

### Clientes desbalanceados e memória limitada (D-118, D-120)

Opcionais, nos três cenários, e só com `--dirichlet_alpha` ou `--label_groups`:

```bash
# clientes de 50 a 600 imagens; 520 KiB de memória, metade para as imagens (339 do MNIST por rodada)
$PY pipelines/executar_pipeline.py --cenario stocfl --dataset mnist --k 4 --label_groups 1 \
    --tam_min 50 --tam_max 600 --memoria_kib 520 --fracao_memoria 0.5 --psi_dados inteiro \
    --n 40 --com_round 50 --num_per_round 40 --batch_size 32 --lr 0.04259 --epochs 3 --tau 0.45 --seed 0 --process 1
```

- **`--tam_min` e `--tam_max`**: cada cliente fica com `n_i ~ U{tam_min, …, tam_max}` amostras da fatia que a partição lhe dá (pasta de dados com `_u{min}-{max}`, gerada com `--process 1`). Os `n_i` têm de caber nas fatias: com `n = 240`, no máximo ~189 no `--label_groups` do MNIST.
- **`--memoria_kib` e `--fracao_memoria`**: a memória para as imagens de treino é o único gargalo do cliente. Em cada rodada, ele carrega uma única amostra de `min(n_i, limite)` imagens, contadas em uint8 (784 B no MNIST, 3.072 B no CIFAR), e treina com ela o modelo do cluster e o global. A amostra depende só de `(seed, rodada, cliente)`.
- **`--psi_dados`**: `inteiro` (padrão) calcula o `Ψ` no dataset inteiro, em lotes que cabem no limite; `amostra`, só na amostra da rodada.
- **`--fedavg_ponderado`**: `1` pondera o FedAvg pelo nº de imagens com que cada cliente treinou na rodada. O padrão é `1` com `--memoria_kib` e `0` sem ela, e sem ela as execuções antigas ficam idênticas bit a bit.
- **Saída a mais:** `memoria.pkl`, com o orçamento, o limite e o `n_i` de cada cliente (guia, seção 4.10).

### Notas sobre a divisão pelo CFL (`cfl` e `stocfl_cfl_tardio`)

A divisão testa a [hipótese da divisão](../../docs/estudos/hipotese-stocfl-divisao-cfl.md) (D-058): dividir com o CFL de Sattler os clusters que o StoCFL encadeou. Depois do treino de cada rodada, nos clusters candidatos (com algum par de `Ψ` de cosseno ≤ `τ`; no `cfl`, todo cluster de 2+ membros), o critério do CFL olha as atualizações `ΔW` dos membros sobre o modelo do cluster: `‖média ΔW‖ < ε1` e `max ‖ΔW_i‖ > ε2`. Se disparar, o cluster é dividido pelo Algoritmo 1 do CFL sobre o cosseno dos `ΔW`, desde que `γ_max < √((1 − α_cross^max)/2)`, e as partes herdam o modelo do pai. Depois de uma divisão, `--after_split` escolhe: `none` (o StoCFL pode juntar as partes de novo), `reanchor` (o modelo global treinado vira a nova âncora e o `Ψ` de todos é recalculado) ou `cannot_link` (as partes não podem voltar a se juntar).

- **`--eps1` e `--eps2` são normas absolutas** e dependem de lr, épocas, batch e modelo; precisam ser calibrados para cada montagem (D-058, D-064, D-073, D-098). A regra do artigo (`ε1` = um décimo da maior norma média) pode ficar abaixo do piso em que a norma média estaciona.
- **A divisão exige todos os clientes em toda rodada** (`--num_per_round` igual a `--n`, sem `--drop`) e `--train 1`.
- **`--gpu_server 1`** deixa na GPU os vetores do servidor (`Ψ`, modelos, `ΔW`, FedAvg e cossenos), que por padrão ficam na CPU. Não é idêntico bit a bit ao padrão (diferenças de até ~1e-5 nos cossenos; D-066). Rode **uma execução por máquina**: 3 ao mesmo tempo renderam ~5 vezes menos.
- **Máquina e determinismo (política 9):** GPUs, drivers e versões do torch diferentes não dão resultados idênticos bit a bit. Para repetir ou retomar uma execução, use a máquina registrada.
- **Saídas:** `cluster.pkl`, `accuracy.pkl`, `cos_rec.log`, `cluster_rec.log`, `accuracy_clients.pkl`, `norms.pkl`, `split_events.pkl`, `psi_cos.pkl` e `timeline.pkl` (guia, seção 4.10). Não grava o `psi.pkl`.

## Onde ficam os dados e os logs

Os caminhos não dependem do diretório de trabalho: `stocfl/caminhos.py` os resolve a partir da localização do código.

| O quê | Onde | Para mudar |
|---|---|---|
| Datasets do torchvision e partições dos clientes | `datasets/`, na raiz do repositório | variável `CLUSTERIZACAO_FL_DADOS` |
| Logs das execuções (`runs-split-rotated-...`) | `projetos/algoritmos/logs/` | variável `CLUSTERIZACAO_FL_LOGS` |

Os dados ficam na raiz do repositório desde a D-116 (antes, em `projetos/algoritmos/datasets/`), e os logs continuam em `projetos/algoritmos/` (D-103), junto dos notebooks dos estudos, porque os orquestradores e as máquinas remotas usam esse caminho. O git ignora `datasets/` (menos o README) e `logs/`. Nas máquinas remotas, que ainda têm os dados em `projetos/algoritmos/datasets/`, aponte `CLUSTERIZACAO_FL_DADOS` para essa pasta ou mova-a para a raiz.

## Estrutura

```
projetos/StoCFL/
├── pipelines/
│   └── executar_pipeline.py        # ponto de entrada: --cenario stocfl | cfl | stocfl_cfl_tardio
├── stocfl/
│   ├── cenarios.py                 # as flags internas que cada cenário fixa
│   ├── argumentos.py               # argparse e validação das combinações de argumentos
│   ├── pipeline.py                 # uma execução: dados, modelo, treinador, pasta de logs e servidor
│   ├── servidor.py                 # ServidorStoCFL: sorteio, observação do Psi, fusão, treino bi-nível, avaliação
│   ├── divisao_cfl.py              # DivisaoCFL: critério de norma, bipartição, reancoragem e cannot-link
│   ├── treino.py                   # TreinadorClientes: os clientes simulados (Psi, treino local, cache de lotes, amostra da rodada)
│   ├── memoria.py                  # memória limitada (--memoria_kib): orçamento, limite de imagens e sortear_amostra
│   ├── avaliacao.py                # avaliar_por_classe: perda, acurácia, recall e precisão por classe
│   ├── similaridade.py             # cosseno, centro do cluster e ordenação dos pares
│   ├── disponibilidade.py          # Disponibilidade: dropout com retorno (--drop)
│   ├── sementes.py                 # fixar_sementes
│   ├── caminhos.py                 # datasets/ e logs/
│   ├── dados/                      # partições: rotação, Dirichlet e grupos de rótulos; tamanhos desbalanceados; leitura dos .pkl
│   └── modelos/                    # MLPMnist, CNNCifar10 e CNNCifar100
├── tests/                          # unittest: cenários, disponibilidade, Dirichlet, avaliação, cache de lotes, memória e tamanhos
├── diagrama-simples-stocfl.md      # diagramas do StoCFL (simples, atividades e sequência)
├── diagrama-atividades-stocfl.md
├── diagrama-sequencia-stocfl.md
└── LICENSE                         # MIT, Dun Zeng (autor do código original)
```

## Testes

Rodam sem GPU, a partir desta pasta e com o `.venv` da raiz. Os do particionador Dirichlet precisam do MNIST em `datasets/mnist/` (na raiz do repositório) (sem ele, são pulados).

```bash
../../.venv/bin/python -m unittest discover -s tests -t . -v
```

## Mapa dos nomes antigos para os novos (D-103)

Os registros em `docs/decisoes.md`, os relatórios e os planos antigos citam os nomes de antes da reorganização.

| Antes (`projetos/StoCFL/`, o código antigo, hoje `projetos/algoritmos/` só com logs e notebooks) | Agora (`projetos/StoCFL/stocfl/`) |
|---|---|
| `StoCFL-FCC+CFL.py`, `StoCFL-FCC+CFL-split.py` (`StandaloneServer`, `SplitServer`) | `servidor.py` (`ServidorStoCFL`) e `divisao_cfl.py` (`DivisaoCFL`), pelo `pipelines/executar_pipeline.py` |
| `StandaloneServer.main` / `SplitServer.main` | `ServidorStoCFL.executar` |
| `inter_cluster_union`, `unite`, `bucket`, `get_cluster` | `fundir_clusters`, `unir`, `agrupar_por_cluster`, `registrar_particao` |
| `find_cluster_content`, `find_client_cluster`, `cluster_parameters`, `psi`, `gmodel`, `anchor` | `membros_do_cluster`, `cluster_do_cliente`, `modelo_do_cluster`, `psi`, `modelo_global`, `ancora` |
| `split_step`, `split`, `reanchor`, `cluster_norms`, `bipartition` | `DivisaoCFL.passo_de_divisao`, `.dividir`, `.reancorar`, `.normas_dos_clusters`, `bipartir` |
| `update_psi_cos`, `evaluate_clients` | `atualizar_cosseno_psi`, `avaliar_clientes` |
| `trainer.py`: `RotatedMNISTTrainer`, `GPUServerTrainer`, `dataset_representation` | `treino.py`: `TreinadorClientes`, `TreinadorClientesNaGPU`, `calcular_psi` (métodos `observar`, `treinar`, `obter_lotes`, `obter_lotes_de_teste`) |
| `functional.py`: `cosine_sim`, `dt_matrix`, `cluster_center`, `parse_matrix`, `evaluate_recall`, `setup_seed`; `cosine_matrix` do `-split.py` | `similaridade.py`: `cosseno`, `matriz_de_cossenos`, `centro_do_cluster`, `ordenar_pares`, `matriz_de_cossenos_em_bloco`; `avaliacao.py`: `avaliar_com_recall` (desde a D-121, `avaliar_por_classe`); `sementes.py`: `fixar_sementes` |
| `availability.py`: `Availability.step` | `disponibilidade.py`: `Disponibilidade.avancar` |
| `datasets.py`: `BaseDataset`, `RotatedMNIST`, `RotatedCIFAR10Partitioner`, `CIFAR100Dirichlet`, `dirichlet_partition` | `dados/`: `ConjuntoDeDados`, `MNISTRotacionado`, `CIFAR10Rotacionado`, `CIFAR100Dirichlet` e `MNISTDirichlet`, `particionar_dirichlet` |
| `LABEL_GROUPS`, `mixed_shards`, `pre_process_label_groups`, `pre_process_cifar10_label_groups`, `pre_process_superclass_groups` (no `-split.py`) | `dados/grupos_de_rotulos.py`: `GRUPOS_DE_CLASSES`, `fatias_misturadas`, `gerar_particoes_mnist`, `gerar_particoes_cifar10`, `gerar_particoes_cifar100` |
| `models/`: `SimpleLinear`, `CNN_CIFAR10`, `CNN_CIFAR100` | `modelos/`: `MLPMnist`, `CNNCifar10`, `CNNCifar100` |
| `./datasets/`, `./logs/` (relativos ao diretório de trabalho) | `caminhos.py`: `DIR_DADOS` (`<raiz>/datasets/`, D-116), `DIR_LOGS` (`projetos/algoritmos/logs/`), absolutos |

**Removido** (D-103): `StoCFL-FCC.py`, `StoCFL-FEMNIST.py`, `fedscale/`, `leaf/`, `settings.py`, `config/`, `models/model.py`, os trainers e as partições de FEMNIST, Shifted MNIST, label skew e Hybrid, o código de MGDA do `functional.py` e o `requirements.txt` do StoCFL. A leitura dos `.pkl` gravados antes da reorganização continua funcionando (`dados/conjunto.py`).

## Citação

Se este código ajudar a sua pesquisa, cite o artigo do StoCFL:

```
@article{zeng2023stochastic,
  title={Stochastic clustered federated learning},
  author={Zeng, Dun and Hu, Xiangjing and Liu, Shiyu and Yu, Yue and Wang, Qifan and Xu, Zenglin},
  journal={arXiv preprint arXiv:2303.00897},
  year={2023}
}
```
