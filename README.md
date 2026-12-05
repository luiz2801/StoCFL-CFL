# cfl_stocfl

Repositório de estudos e implementações de **aprendizado federado com clusterização de clientes** (*Clustered Federated Learning*): CFL (Sattler et al.) e StoCFL (Zeng et al.), para dados não-IID.

Para a explicação detalhada dos algoritmos, das funções, dos bugs conhecidos e da correspondência entre código e artigos, veja o [guia técnico](docs/guia.md).

## Estrutura

```
cfl_stocfl/
├── datasets/                           # datasets baixados e partições dos clientes (ignorado pelo git, exceto o README; D-116)
├── docs/                               # artigos, guia técnico, decisões, relatórios e planos
├── projetos/                           # um subprojeto por algoritmo/implementação
│   ├── clustered-federated-learning/   # CFL original de Sattler et al. (notebook Jupyter)
│   ├── StoCFL/                         # StoCFL, CFL e StoCFL + CFL tardio num pacote só (stocfl/), com um pipeline (FedLab)
│   └── algoritmos/                     # logs e notebooks dos estudos, sem código
├── apresentações/                      # slides em LaTeX (Beamer) do CFL e do StoCFL
├── pyproject.toml, uv.lock, .python-version  # ambiente único com o uv (`uv sync`; D-132)
├── setup.sh                            # detecta o hardware e roda o uv sync com o torch certo
├── requirements.txt                    # as mesmas dependências, para quem usa pip
└── .venv/                              # ambiente virtual Python 3.12 único, com tudo para rodar os projetos
```

## Projetos

| Projeto | Algoritmo | Como executar | Situação |
|---|---|---|---|
| [clustered-federated-learning](projetos/clustered-federated-learning/) | CFL, divisivo, com PyTorch | Notebook `clustered_federated_learning.ipynb` | Funciona; algoritmo corrigido para seguir o artigo (ver guia, seção 3.10) |
| [StoCFL](projetos/StoCFL/) | StoCFL (aglomerativo, com FedLab 1.2.1), CFL isolado e StoCFL + CFL tardio, sobre o mesmo servidor | `python pipelines/executar_pipeline.py --cenario stocfl \| cfl \| stocfl_cfl_tardio` | Os três cenários rodam, e o algoritmo foi corrigido para seguir o artigo (ver guia, seção 4.16). Tem dropout com retorno opcional (`--drop`; guia, seção 4.1), rótulos non-IID por Dirichlet (`--dirichlet_alpha`, no MNIST, no CIFAR-10 e no CIFAR-100) ou por grupos de classes com gabarito (`--label_groups`), a divisão pelo CFL (D-058, D-097, D-098) e, opcionais, clientes desbalanceados com memória limitada (`--tam_min`, `--memoria_kib`, com o FedAvg ponderado; D-118, D-120). O efeito do dropout foi medido (guia, seção 4.11; [relatório do dropout](docs/estudos/relatorio-dropout.md)). Reorganizado em pacote, com nomes em português, na D-103: o resultado é idêntico bit a bit ao dos scripts antigos (guia, seção 4.11) |
| [algoritmos](projetos/algoritmos/) | Logs e notebooks dos estudos | Notebooks em `projetos/algoritmos/notebooks/` | Sem código desde a D-103; os dados (`datasets/`) ficam na raiz do repositório desde a D-116; os notebooks leem os logs de `logs/` ou os JSONs de resultados (política 7) |

## Ambiente

- O `.venv/` da raiz é o **único ambiente** do repositório e serve para rodar o CFL e o StoCFL, além dos notebooks (o kernel Jupyter é o `.venv`). Para criá-lo ou recriá-lo:

  ```bash
  ./setup.sh              # detecta o hardware e chama o uv sync com o extra certo (recomendado)
  uv sync                 # torch do PyPI: Linux com CUDA (cai para CPU sem GPU), macOS (MPS/CPU), Windows (CPU)
  uv sync --extra cu132   # força o build CUDA 13.2, o das simulações
  uv sync --extra cpu     # força o build só CPU (download menor)
  ```

  O [pyproject.toml](pyproject.toml) fixa o Python 3.12 e as versões das simulações (lista abaixo), e o `uv.lock` fixa o resto (D-132). O [setup.sh](setup.sh) usa o `cu132` com GPU NVIDIA cujo driver aceite CUDA ≥ 13.2; com driver mais antigo, instala o build CPU e avisa para atualizar o driver; no macOS, o `uv sync` puro; sem GPU NVIDIA, o build CPU (GPUs Intel e AMD não são usadas). `./setup.sh --dry-run` só mostra o comando. Sem o uv, o caminho antigo continua valendo: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt` (o `requirements.txt` não fixa as versões; mantenha os dois em sincronia).

- O [requirements.txt](requirements.txt) da raiz reúne as dependências dos projetos (`fedlab==1.2.1`, `torch`, `torchvision`, `scikit-learn`, `pandas`, `matplotlib`, `plotly` e outros; o `cvxopt` e o `spacy`, que só o código removido na D-103 usava, saíram, embora ainda estejam instalados no `.venv`).
- Instalado em 2026-11-05: Python 3.12.3, torch 2.15.0 (build `cu132`, com CUDA; o pipeline usa a GPU se houver), torchvision 0.29.2, `fedlab` 1.2.1, scikit-learn 1.9.1, numpy 2.5.4, pandas 3.1.1, matplotlib 3.11.2, plotly 7.1.0, nbformat 5.11.1, spacy 3.8.18, cvxopt 1.3.3 e Pillow 13.0.0. Em 2026-12-05 foi acrescentado o `kaleido` 1.5.2, para exportar as figuras do notebook em SVG (D-139); o Chrome que ele usa veio do `plotly_get_chrome`. O guia (seção 4.11) registra que o StoCFL já tinha sido testado antes com torch 2.15 em CPU.
- A raiz é o único repositório git (branch `main`, sem remote). Os subprojetos não têm `.git` próprio; o histórico original deles foi removido, e a autoria está nos créditos abaixo.

## Créditos

Este repositório parte de trabalhos de outros autores, que aqui são estudados e **modificados**. Ao unificar tudo em um só repositório, o histórico git original de cada projeto foi removido (D-008 em [docs/decisoes.md](docs/decisoes.md)). Por isso a autoria e a origem ficam registradas aqui.

| Projeto | Autoria original | Origem | Licença |
|---|---|---|---|
| `projetos/clustered-federated-learning/` (CFL) | Felix Sattler (Fraunhofer HHI; commits também como `felisat`), com Klaus-Robert Müller e Wojciech Samek, autores do artigo *Clustered Federated Learning: Model-Agnostic Distributed Multi-Task Optimization under Privacy Constraints* ([arXiv:1910.01991](https://arxiv.org/abs/1910.01991)) | Repositório [felisat/clustered-federated-learning](https://github.com/felisat/clustered-federated-learning), de 2020 | MIT, segundo o mantenedor deste repositório. **A origem dessa informação precisa ser confirmada:** o repositório original não tem arquivo de licença, e o README dele não menciona licença (verificado em 2026-11-04). Sem o texto, o aviso de copyright não pode ser acrescentado aqui. |
| `projetos/StoCFL/` (StoCFL; antes `projetos/clusterizacao-fl/`, D-119) | Dun Zeng, Xiangjing Hu, Shiyu Liu, Yue Yu, Qifan Wang e Zenglin Xu, autores do artigo *StoCFL* ([arXiv:2303.00897](https://arxiv.org/abs/2303.00897)). Os commits originais são de Dun Zeng e de `Zed`/`zed`. | Código publicado pelos autores (URL não registrado) | MIT, Copyright (c) 2023 Dun Zeng ([LICENSE](projetos/StoCFL/LICENSE)) |

- **Código de terceiros:** o StoCFL original trazia o FedScale, o LEAF (com o adaptador do FedLab) e o Faster R-CNN adaptado por Jianwei Yang, que **foram removidos na D-103** (nenhum cenário os usava); continuam no histórico do git, com as licenças originais.
- **Modificações neste repositório** (feitas por `luiz2801`, a partir de 2026-11-04): documentação em `docs/`, diagramas Mermaid de cada algoritmo, `CLAUDE.md`, as correções do CFL e do StoCFL para seguir o texto dos artigos (D-014 em [docs/decisoes.md](docs/decisoes.md)), o dropout com retorno, a divisão pelo CFL no StoCFL, a reorganização do StoCFL em pacote com um pipeline (D-103), os clientes desbalanceados com memória limitada (D-118, D-120) e as mudanças que vierem nos algoritmos. O que não está listado aqui continua sendo obra dos autores originais.

## Licença

Este repositório usa a licença **MIT** ([LICENSE](LICENSE)), Copyright (c) 2026 luiz2801. O texto do copyright pode ser ajustado pelo mantenedor, por exemplo para o nome completo.

Os subprojetos são MIT e mantêm o aviso de copyright dos autores originais: `StoCFL` (código de Dun Zeng) tem arquivo `LICENSE` próprio. O CFL (Felix Sattler) é MIT segundo o mantenedor, mas não tem arquivo `LICENSE` aqui nem no repositório original (ver a tabela de créditos). A MIT exige manter o aviso de copyright nas cópias e modificações, então não remova os arquivos `LICENSE`.

## Documentação por diretório

- [docs/](docs/README.md): artigos e guia técnico
- [projetos/](projetos/README.md): visão dos projetos
- [projetos/StoCFL/](projetos/StoCFL/README.md): como rodar os três cenários, a estrutura do pacote e o mapa dos nomes antigos
