# Guia do projeto: CFL e StoCFL

Este guia explica os dois códigos de *Clustered Federated Learning* deste diretório: o que cada algoritmo faz, quais funções fazem o quê, o fluxo de execução, as variáveis e o efeito de cada uma no resultado, além de bugs conhecidos e orientações para quem for modificar o código, seja uma pessoa ou um agente de IA.

> Todas as referências `arquivo:linha` são relativas a `cfl_stocfl/projetos/`. O guia foi escrito a partir da leitura do código **e dos dois artigos** (os PDFs em `docs/`: CFL no *IEEE TNNLS* 2021 e StoCFL na *Neural Networks* 2025). O `.venv` da raiz é o ambiente único do repositório e, desde 2026-11-05, tem tudo para rodar o código (`requirements.txt` da raiz; ver a seção 4.11). As verificações por execução de 2026-11-04 foram feitas em ambientes temporários fora do repositório (ver o fim da seção 8).
>
> Onde ler o quê: as seções 3.1–3.8 e 4.1–4.14 descrevem **o código**. As seções **3.9–3.10** e **4.15–4.17** descrevem **os artigos** (teoria, experimentos, hiperparâmetros recomendados) e o **mapa artigo ↔ código**, isto é, onde a implementação segue ou diverge do que o artigo propõe.

---

## Sumário

1. [Visão geral do repositório](#1-visão-geral-do-repositório)
2. [Conceitos comuns](#2-conceitos-comuns)
3. [CFL: Clustered Federated Learning (Sattler et al.)](#3-cfl--clustered-federated-learning-sattler-et-al)
4. [StoCFL: Stochastic Clustered Federated Learning (Zeng et al.)](#4-stocfl--stochastic-clustered-federated-learning-zeng-et-al)
5. [CFL × StoCFL: comparação](#5-cfl--stocfl--comparação)
6. [Orientações para agentes de IA e mantenedores](#6-orientações-para-agentes-de-ia-e-mantenedores)
7. [Glossário](#7-glossário)
8. [Referências e versões dos artigos](#8-referências-e-versões-dos-artigos)

---

## 1. Visão geral do repositório

```
cfl_stocfl/
├── pyproject.toml, uv.lock             # ambiente único com o uv (`uv sync`; D-132)
├── requirements.txt                    # as mesmas dependências, para o pip
├── .venv/                              # Python 3.12 único, com torch, fedlab etc.
├── datasets/                           # datasets baixados e partições dos clientes (ignorado pelo git; D-116)
├── docs/                               # índice em docs/README.md (D-140)
│   ├── guia.md                         # este guia
│   ├── decisoes.md, backlog.md         # registro das decisões e trabalho aprovado para depois
│   ├── artigos/                        # PDFs: CFL (IEEE TNNLS, 2021) e StoCFL (Neural Networks, 2025)
│   ├── estudos/                        # relatórios, hipótese e artigo sobre os estudos
│   ├── planos/                         # planos das implementações já feitas
│   ├── operacao/                       # guia para retomar uma simulação (D-128)
│   ├── paginas/                        # fontes HTML das páginas publicadas (máquinas, métricas)
│   ├── resultados/                     # resultados das execuções em JSON compactado (D-041)
│   └── figuras/                        # gráficos do notebook memoria-d121 em SVG (D-139)
└── projetos/
    ├── clustered-federated-learning/   # CFL (Sattler, Müller, Samek, 2019)
    │   ├── clustered_federated_learning.ipynb   # PONTO DE ENTRADA: experimento completo
    │   ├── fl_devices.py                   # Client, Server, operações sobre pesos, similaridade
    │   ├── data_utils.py                   # partição Dirichlet não-IID + Subset com transform
    │   ├── models.py                       # ConvNet (EMNIST, 62 classes)
    │   └── helper.py                       # logger de experimento + gráficos
    ├── StoCFL/                         # StoCFL, CFL e StoCFL + CFL tardio, modularizado (D-103; código de Zeng et al., 2023)
    │   ├── pipelines/executar_pipeline.py  # PONTO DE ENTRADA: --cenario stocfl | cfl | stocfl_cfl_tardio
    │   ├── stocfl/
    │   │   ├── cenarios.py, argumentos.py, pipeline.py   # o que roda e com quais flags
    │   │   ├── servidor.py                 # ServidorStoCFL: sorteio, observação, fusão, treino bi-nível, avaliação
    │   │   ├── divisao_cfl.py              # DivisaoCFL: critério de norma, bipartição, reancoragem, cannot-link
    │   │   ├── treino.py, avaliacao.py     # clientes simulados e avaliação com recall por classe
    │   │   ├── similaridade.py, disponibilidade.py, sementes.py, caminhos.py
    │   │   ├── dados/                      # partições: rotação, Dirichlet e grupos de rótulos
    │   │   └── modelos/                    # MLPMnist, CNNCifar10, CNNCifar100
    │   ├── tests/                          # testes unittest (cenários, disponibilidade, Dirichlet, avaliação, cache de lotes)
    │   └── diagrama-*-stocfl.md            # diagramas do StoCFL (simples, atividades e sequência)
    └── algoritmos/                     # logs e notebooks dos estudos (sem código)
        ├── logs/                           # logs, JSONs de resultados e orquestradores (ignorado pelo git)
        └── notebooks/                      # notebooks dos estudos, por tema (D-085; índice em notebooks/README.md)
```

| Projeto | Linguagem/stack | Como roda | Framework FL |
|---|---|---|---|
| CFL | PyTorch puro | Notebook Jupyter | implementação própria (`fl_devices.py`) |
| StoCFL (e o CFL isolado e o tardio) | PyTorch + **FedLab 1.2.1** | Pipeline Python via CLI (`argparse`) | `fedlab` (serialização, agregação, classes base) |

Os dois são simulações em uma única máquina: não há rede, e "clientes" e "servidor" são objetos no mesmo processo.

**Diagramas.** Cada algoritmo tem um diagrama simples, com só os passos do processo, para quem não conhece o código ([CFL](../projetos/clustered-federated-learning/diagrama-simples-cfl.md), [StoCFL](../projetos/StoCFL/diagrama-simples-stocfl.md)), e os diagramas técnicos de atividades e de sequência, com funções e argumentos (`diagrama-atividades-*.md` e `diagrama-sequencia-*.md` na pasta de cada projeto).

---

## 2. Conceitos comuns

- **Federated Learning (FL):** vários clientes treinam um modelo com dados locais que nunca saem do cliente. O servidor só recebe pesos ou atualizações e os agrega.
- **FedAvg:** o servidor faz a média dos pesos (ou atualizações) dos clientes. Nos dois códigos a média é **uniforme**, sem ponderar pelo tamanho do dataset de cada cliente.
- **Heterogeneidade (não-IID):** quando os clientes têm distribuições de dados diferentes, um único modelo global fica ruim para todos. Exemplos usados aqui:
  - *rotação* (mesmos rótulos, imagens rotacionadas): muda P(x) e P(y|x);
  - *label shift* (mesmas imagens, rótulos deslocados): muda P(y|x);
  - *label skew* (cada cliente vê só algumas classes): muda P(y);
  - *feature skew* (MNIST × FashionMNIST): domínios de entrada diferentes.
- **Clustered FL:** agrupar clientes com distribuições parecidas e treinar **um modelo por cluster**.
- **Sinal de similaridade:** os dois algoritmos comparam clientes pela **similaridade de cosseno entre vetores de atualização de pesos**. Clientes com a mesma distribuição tendem a "puxar" o modelo na mesma direção.

---

## 3. CFL: Clustered Federated Learning (Sattler et al.)

Artigo: *Sattler, Müller, Samek. "Clustered Federated Learning: Model-Agnostic Distributed Multitask Optimization Under Privacy Constraints", IEEE TNNLS 32(8), 2021, pp. 3710–3722 (arXiv:1910.01991).* Teoria e experimentos em 3.9; correspondência com o notebook em 3.10.

### 3.1 O que o algoritmo faz

O CFL é **divisivo (top-down)**:

1. Começa com **um único cluster** com todos os clientes, o que equivale a FedAvg comum.
2. A cada rodada, cada cliente calcula sua atualização `ΔW_i` (treino local a partir do modelo do seu cluster).
3. Para cada cluster, o servidor mede:
   - `mean_norm = ‖ média_i ΔW_i ‖`: se é pequeno, o modelo do cluster chegou perto de um ponto estacionário do objetivo **conjunto**;
   - `max_norm = max_i ‖ΔW_i‖`: se é grande, algum cliente ainda está longe do **seu próprio** ótimo.
4. **Critério de divisão (Algoritmo 5 do artigo):** se `mean_norm < EPS_1` **e** `max_norm > EPS_2`, os clientes do cluster têm distribuições incongruentes. O servidor calcula a bipartição com o Algoritmo 1 do artigo, equivalente a *single linkage*, sobre a matriz de similaridade de cosseno entre os `ΔW_i`, e calcula `α_cross^max`, o maior cosseno entre os dois lados. A divisão só é aceita se `GAMMA_MAX < √((1 − α_cross^max)/2)`.
5. Cada cluster continua o FedAvg separadamente. Clusters **só se dividem**, nunca se fundem.
6. Antes de cada divisão, e no fim, o modelo do cluster é guardado em cache. No final, cada cliente pode escolher, entre os modelos guardados, o que dá maior acurácia na sua validação.

Intuição: o FedAvg converge para um ponto que é ótimo "em média". Se ali a média dos gradientes é ~0 mas os gradientes individuais são grandes, os clientes estão puxando em direções opostas, e o cosseno entre eles mostra quem puxa para onde. A justificativa matemática (Teorema da Separação e critérios de norma) está em 3.9.

### 3.2 Arquivos e funções

#### `fl_devices.py`: núcleo do algoritmo

| Função/método | Linha | O que faz |
|---|---|---|
| `device` | [fl_devices.py:6](../projetos/clustered-federated-learning/fl_devices.py#L6) | `"cuda"` se disponível, senão `"cpu"` (global). |
| `train_op(model, loader, optimizer, epochs)` | [fl_devices.py:8](../projetos/clustered-federated-learning/fl_devices.py#L8) | Treino SGD padrão com `CrossEntropyLoss`. Retorna a loss média da **última** época. |
| `eval_op(model, loader)` | [fl_devices.py:25](../projetos/clustered-federated-learning/fl_devices.py#L25) | Acurácia no loader. ⚠️ Chama `model.train()` em vez de `model.eval()` (inofensivo para a `ConvNet`, que não tem dropout/BN). |
| `copy(target, source)` | [fl_devices.py:43](../projetos/clustered-federated-learning/fl_devices.py#L43) | `target[k].data = source[k].data.clone()` para cada parâmetro (in-place no modelo). |
| `subtract_(target, minuend, subtrahend)` | [fl_devices.py:47](../projetos/clustered-federated-learning/fl_devices.py#L47) | `target = minuend − subtrahend` (usado para `dW = W − W_old`). |
| `reduce_add_average(targets, sources)` | [fl_devices.py:51](../projetos/clustered-federated-learning/fl_devices.py#L51) | Para cada `target`: `target += média(sources)`. É a agregação FedAvg sobre atualizações. |
| `flatten(source)` | [fl_devices.py:57](../projetos/clustered-federated-learning/fl_devices.py#L57) | Concatena todos os tensores de um dict de parâmetros em um vetor 1-D. |
| `pairwise_angles(sources)` | [fl_devices.py:61](../projetos/clustered-federated-learning/fl_devices.py#L61) | Matriz N×N de **similaridade de cosseno** entre as atualizações (apesar do nome, não é ângulo). |
| `FederatedTrainingDevice` | [fl_devices.py:73](../projetos/clustered-federated-learning/fl_devices.py#L73) | Base: cria o modelo e `self.W` = dict `{nome: Parameter}` (referências **vivas** aos parâmetros do modelo). |
| `Client.__init__` | [fl_devices.py:85](../projetos/clustered-federated-learning/fl_devices.py#L85) | Cria otimizador, divide os dados em treino/validação (`train_frac`), cria `dW` e `W_old`. |
| `Client.synchronize_with_server` | [fl_devices.py:102](../projetos/clustered-federated-learning/fl_devices.py#L102) | `W ← W_servidor`. Usado só na rodada 1, para todos partirem da mesma inicialização. |
| `Client.compute_weight_update` | [fl_devices.py:105](../projetos/clustered-federated-learning/fl_devices.py#L105) | `W_old ← W`; treina; `dW ← W − W_old`. |
| `Client.reset` | [fl_devices.py:111](../projetos/clustered-federated-learning/fl_devices.py#L111) | `W ← W_old`. Desfaz o treino local; o efeito fica guardado só em `dW`. |
| `Server.select_clients` | [fl_devices.py:121](../projetos/clustered-federated-learning/fl_devices.py#L121) | Amostra `frac` dos clientes (o notebook usa `frac=1.0`). |
| `Server.aggregate_weight_updates` | [fl_devices.py:124](../projetos/clustered-federated-learning/fl_devices.py#L124) | ⚠️ **Quebrado e não usado**: passa `target=` em vez de `targets=`. |
| `Server.compute_pairwise_similarities` | [fl_devices.py:127](../projetos/clustered-federated-learning/fl_devices.py#L127) | `pairwise_angles` sobre os `dW` de todos os clientes. |
| `Server.cluster_clients(S)` | [fl_devices.py:130](../projetos/clustered-federated-learning/fl_devices.py#L130) | Algoritmo 1 do artigo: percorre os pares em ordem decrescente de similaridade e funde os grupos que os contêm até restarem 2. Retorna `c1, c2` como **posições dentro de S**, e não ids de cliente; o notebook os converte com `idc[c1]` e `idc[c2]`. |
| `Server.aggregate_clusterwise` | [fl_devices.py:144](../projetos/clustered-federated-learning/fl_devices.py#L144) | Para cada cluster: `W_i += média(dW_j, j ∈ cluster)` em todos os membros. |
| `Server.compute_max_update_norm` | [fl_devices.py:150](../projetos/clustered-federated-learning/fl_devices.py#L150) | `max_i ‖dW_i‖`. |
| `Server.compute_mean_update_norm` | [fl_devices.py:154](../projetos/clustered-federated-learning/fl_devices.py#L154) | `‖média_i dW_i‖`. |
| `Server.cache_model` | [fl_devices.py:158](../projetos/clustered-federated-learning/fl_devices.py#L158) | Guarda `(ids, cópia dos pesos, acurácias desses clientes)` em `server.model_cache`. |

O servidor **nunca atualiza o próprio `W`**. A agregação é aplicada diretamente nos `W` dos clientes. Como todos os membros de um cluster partem do mesmo `W` e recebem a mesma média, eles continuam idênticos ("modelo do cluster" = `W` de qualquer membro).

#### `data_utils.py`

| Função | Linha | O que faz |
|---|---|---|
| `split_noniid(train_idcs, train_labels, alpha, n_clients)` | [data_utils.py:4](../projetos/clustered-federated-learning/data_utils.py#L4) | Para cada classe, sorteia proporções `Dirichlet(alpha)` entre os clientes e divide as amostras da classe nessas proporções. Os clientes ficam com tamanhos e distribuições de rótulos diferentes. |
| `CustomSubset` | [data_utils.py:26](../projetos/clustered-federated-learning/data_utils.py#L26) | `Subset` com `subset_transform` próprio. É por ele que cada cliente recebe sua transformação (ex.: rotação 180°). |

#### `models.py`

`ConvNet` ([models.py:5](../projetos/clustered-federated-learning/models.py#L5)): `1×28×28 → conv5(6) → pool → conv5(16) → pool → 256 → Linear(62)`. As 62 saídas correspondem às classes do EMNIST `byclass`.

#### `helper.py`

- `ExperimentLogger.log(dict)` ([helper.py:5](../projetos/clustered-federated-learning/helper.py#L5)): acumula cada chave em uma lista (`cfl_stats.acc_clients`, `cfl_stats.split`, ...).
- `display_train_stats(...)` ([helper.py:15](../projetos/clustered-federated-learning/helper.py#L15)): à esquerda, acurácia média ± desvio dos clientes com linhas verticais nas divisões; à direita, `mean_norm` e `max_norm` com as retas `EPS_1`/`EPS_2`.

### 3.3 Fluxo de execução (notebook `clustered_federated_learning.ipynb`)

| Célula | O que acontece |
|---|---|
| 0 | Imports; `torch.manual_seed(42)`, `np.random.seed(42)`. |
| 2 | Baixa EMNIST `byclass` (62 classes). Embaralha e pega 10.000 amostras de treino e 10.000 de teste. `split_noniid` divide o treino entre `N_CLIENTS` com `DIRICHLET_ALPHA`. |
| 3 | Histograma da distribuição de rótulos por cliente. |
| 5 | **Cria a estrutura de clusters real:** clientes `0–4` recebem `RandomRotation((180,180))` e clientes `5–9` não. O ground truth são 2 grupos. |
| 6 | Cria `Client`s (`ConvNet`, `SGD(lr=0.1)`, batch 128, 80/20 treino/val) e o `Server`. |
| 7 | Mostra amostras dos clientes 0 e 5. |
| 9 | **Loop principal do CFL** (pseudocódigo abaixo). |
| 11–12 | Monta a tabela `clientes × modelos em cache` com acurácias e destaca o melhor modelo por cliente. |

Pseudocódigo da célula 9:

```text
cluster_indices = [[0, 1, ..., N-1]]                  # 1 cluster com todos
for r in 1..COMMUNICATION_ROUNDS:
    if r == 1: todo cliente copia W do servidor        # mesma inicialização
    participating = server.select_clients(clients, frac=1.0)
    for c in participating:
        c.compute_weight_update(epochs=1)              # W_old←W; treina; dW←W−W_old
        c.reset()                                      # W←W_old
    S = cos(dW_i, dW_j) para TODOS os clientes (N×N)

    novos = []
    for C in cluster_indices:
        max_norm  = max_{i∈C} ‖dW_i‖
        mean_norm = ‖mean_{i∈C} dW_i‖
        if mean_norm < EPS_1 and max_norm > EPS_2 and |C| > 1:
            c1, c2 = Alg1(S[C][:, C])                 # c1 e c2 são posições dentro de C
            alpha_cross_max = max S entre C[c1] e C[c2]
            if GAMMA_MAX < sqrt((1 - alpha_cross_max) / 2):
                server.cache_model(C, W de C[0], acc_clients da rodada anterior)
                novos += [C[c1], C[c2]]
                log split = r
            else:
                novos += [C]
        else:
            novos += [C]
    cluster_indices = novos
    server.aggregate_clusterwise(...)                  # W_i += média(dW) do seu cluster
    acc_clients = [c.evaluate() for c in clients]      # acurácia na validação local (20%)
    log(acc_clients, mean_norm, max_norm, r, cluster_indices); plota

ao final: cache_model de cada cluster final
```

```text
 rodada r ──► clientes treinam (dW) ──► reset W ──► S = cos(dW)
                                                     │
            ┌────────────── para cada cluster C ◄────┘
            │  mean_norm < EPS_1  e  max_norm > EPS_2 ?
            │        sim ──► bipartição de C por S ──► GAMMA_MAX < √((1−α_cross^max)/2) ?
            │                     sim ──► cache do modelo e divisão de C
            │                     não ──► mantém C
            │        não ──► mantém C
            └──► agregação por cluster (FedAvg intra-cluster) ──► avaliação ──► r+1
```

### 3.4 Estado e estruturas de dados

| Estrutura | Onde | Conteúdo |
|---|---|---|
| `client.W` | `Client` | dict `nome → Parameter` (pesos vivos do modelo do cliente). |
| `client.W_old` / `client.dW` | `Client` | pesos antes do treino local / atualização da rodada. |
| `client.optimizer` | `Client` | SGD puro **por cliente**, sem estado entre rodadas. |
| `cluster_indices` | notebook | lista de arrays de ids de cliente; define a partição atual. |
| `client_clusters` | notebook | mesma partição, como listas de objetos `Client`. |
| `server.model_cache` | `Server` | lista de `(ids, pesos, acurácias)`; a 1ª entrada costuma ser o modelo FL global. |
| `cfl_stats` | notebook | `acc_clients`, `mean_norm`, `max_norm`, `rounds`, `clusters`, `split`. |

### 3.5 Variáveis e impacto no resultado

| Variável | Valor | Onde | Efeito |
|---|---|---|---|
| `N_CLIENTS` | 10 | célula 2 | Nº de clientes. ⚠️ A regra de rotação `i < 5` (célula 5) e `np.zeros([10, ...])` (célula 11) estão fixas no código e precisam ser ajustadas junto. |
| `DIRICHLET_ALPHA` | 1.0 | célula 2 | Heterogeneidade de rótulos **dentro** dos grupos. α pequeno (ex. 0.1) faz cada cliente ver poucas classes; isso aumenta o ruído na similaridade e pode atrapalhar a separação por rotação. α grande deixa os rótulos quase uniformes e a rotação vira o único sinal. |
| tamanho treino/teste | 10.000 / 10.000 | célula 2 | Menos dados por cliente geram `dW` mais ruidosos. O conjunto de teste do servidor **não é usado** no loop. |
| rotação 180° em `i<5` | — | célula 5 | Define o ground truth (2 clusters). Trocar ou adicionar transformações cria outros cenários. |
| `lr` | 0.1 | célula 6 | Escala diretamente `‖dW‖`; **EPS_1/EPS_2 precisam ser recalibrados** se mudar. |
| `batch_size` | 128 | `Client.__init__` | Menor batch dá mais passos por época, normas maiores e mais ruído. |
| `train_frac` | 0.8 | `Client.__init__` | Fração para treino; o resto é a validação usada em `evaluate`. |
| `epochs` | 1 | `compute_weight_update` | Mais épocas dão `dW` maiores e mais "específicos" do cliente (sinal mais forte, mas também mais deriva). |
| `COMMUNICATION_ROUNDS` | 80 | célula 9 | Duração total. |
| `EPS_1` | 0.2 | célula 9 | Limiar de "convergência" do cluster (`mean_norm < EPS_1`). **Maior** divide mais cedo, possivelmente antes do FL convergir, com similaridades ruidosas. **Menor** espera mais ou nunca divide. Regra do artigo: o mais pequeno que o tempo permitir, em torno de `max_t ‖média dW‖ / 10` (3.9.8). Aqui a regra daria 0.03–0.04, que nunca dispara: o ruído do SGD mantém `mean_norm` em ~0.10–0.15 mesmo em 200 rodadas. Com `EPS_1 = 0.15`, 2 de 4 seeds não dividiram em 80 rodadas (D-015). |
| `EPS_2` | 0.8 | célula 9 | Limiar de "incongruência" (`max_norm > EPS_2`). **Menor** divide com mais facilidade (risco de dividir grupos homogêneos): com 0.5, houve de 3 a 6 divisões extras por seed, algumas nas rodadas 3 e 4. **Maior** divide menos (risco de nunca separar). Regra do artigo: `EPS_2 ∈ [EPS_1, 10·EPS_1]`; aqui a razão é 4. |
| `GAMMA_MAX` | 0.5 | célula 9 | Limite assumido para o erro relativo do gradiente empírico (`γ_max` do artigo, em `[0, 1)`, sem valor informado). A divisão só é aceita se `GAMMA_MAX < √((1−α_cross^max)/2)`, ou seja, com 0.5 são rejeitadas as bipartições em que os dois lados têm um par com cosseno acima de 0.5. **Maior** rejeita mais; 0 nunca rejeita. No cenário do notebook, nenhum valor separa as divisões corretas das extras: os limites se sobrepõem (corretas 0.712–0.766; extras 0.716 e 0.785, em 13 seeds). D-015. |
| `frac` | 1.0 | célula 9 | ⚠️ Com `frac < 1`, quem não participou mantém o `dW` antigo, mas entra mesmo assim na similaridade e na agregação. O código assume participação total. |
| seeds | 42 | célula 0 | Reprodutibilidade da partição e da inicialização. |

Regra prática: `EPS_1` e `EPS_2` são valores **absolutos de norma** e dependem de lr, épocas, batch, tamanho dos dados e arquitetura. Para calibrar, rode sem divisões e observe as curvas `mean_norm`/`max_norm` no gráfico da direita. Aplicando a recomendação do artigo (3.9.8): escolha `EPS_1` perto de um décimo do valor máximo que `mean_norm` atingiu, e `EPS_2` entre `EPS_1` e `10·EPS_1`, abaixo do nível em que `max_norm` estaciona. Se `max_norm` cai a zero junto com `mean_norm`, os clientes são congruentes e **não** deve haver divisão.

### 3.6 Saídas

- Gráficos ao vivo (`display_train_stats`) a cada rodada.
- `cfl_stats.split`: rodadas em que houve divisão (repetida se mais de um cluster dividiu na mesma rodada).
- `cfl_stats.clusters[-1]`: partição final.
- Tabela final (células 11–12): `results[cliente, modelo]` = acurácia do cliente com cada modelo do cache (0 se o cliente não pertencia àquele cluster). O máximo por cliente é destacado. A coluna do modelo FL é a do momento da 1ª divisão, então parte do ganho vem das rodadas a mais: sem divisão, o FL chega a ~0.60 em 80 rodadas, e os modelos de cluster, a ~0.71.

Obs.: `mean_norm`/`max_norm` registrados por rodada são os do **último** cluster iterado, não de todos.

### 3.7 Bugs, pegadinhas e compatibilidade

1. **Bug de índices na 2ª divisão em diante (corrigido em 2026-11-04).** `cluster_clients` recebe a submatriz `S[idc][:, idc]` e devolve **posições** dentro de `idc`, mas o notebook fazia `cluster_indices_new += [c1, c2]` como se fossem ids de cliente. Na 1ª divisão `idc = [0..N-1]` e funcionava por coincidência. Ao dividir um subcluster (ex. `[5..9]`) os ids saíam errados: clientes duplicados ou faltando. Agora é `cluster_indices_new += [idc[c1], idc[c2]]`. Antes da correção, executando o `cluster_clients` real: com 10 clientes em três grupos (`{0,1,2}`, `{3–6}`, `{7–9}`), a 2ª divisão de `[3..9]` gerou `[[0,1,2], [4,5,6], [0,1,2,3]]`, sem os clientes 7, 8 e 9 e com 0, 1 e 2 duplicados. O bug afetava o cenário do próprio notebook: em 12 seeds com EMNIST real, 7 fizeram mais de uma divisão e 4 terminaram com partição inválida. Na seed 7 a partição foi `[[0,1,3], [2,4], [0,1,2,3,4]]`, com os clientes 5 a 9 fora de todos os clusters. A acurácia final dessas 4 seeds ficou entre 0.61 e 0.72, e a correção a levou a 0.72–0.76. A seed 42, a do notebook, faz uma só divisão, e por isso a saída salva não mostrava o problema. A recursão do Algoritmo 3 do artigo (até K−1 divisões) também não funcionava.
2. `Server.aggregate_weight_updates` está quebrado (`target=` em vez de `targets=`, e `server.W` não é lista). Não é usado.
3. `eval_op` usa `model.train()`; troque por `model.eval()` se usar um modelo com dropout/BN.
4. **Compatibilidade com versões novas (corrigida em 2026-11-04):** o código usava `AgglomerativeClustering(affinity=...)`, removido no scikit-learn 1.4; `iter(loader).next()`; `data.train_labels`; e um `CustomSubset` sem `__getitems__`, que o torch 2.15 exige. O notebook inteiro foi executado com Python 3.12, torch 2.15 e scikit-learn 1.9.
5. Não há `requirements.txt`. Dependências: `torch`, `torchvision`, `numpy`, `matplotlib`, `pandas`, `IPython/jupyter`.
6. `acc_clients` usado em `cache_model` é o da rodada **anterior**; na rodada 1, é o do modelo inicial, calculado logo depois da sincronização.

### 3.8 Como rodar

```bash
pip install torch torchvision numpy matplotlib pandas jupyter
cd clustered-federated-learning
jupyter notebook clustered_federated_learning.ipynb
```

O EMNIST é baixado em `datasets/emnist/` (na raiz do repositório; `root="../../datasets/emnist"`, D-116). Antes da D-116, ia para `./EMNIST`, na pasta do notebook.

### 3.9 Fundamentos do artigo (por que o algoritmo funciona)

Fonte: versão publicada no *IEEE TNNLS*, vol. 32, nº 8, 2021, pp. 3710–3722 (PDF em `docs/`). A numeração de equações abaixo é a dessa versão; a do arXiv v1 difere em 1 ou 2 números. As fórmulas estão em texto simples. Para o que o notebook de fato implementa, veja 3.10.

#### 3.9.1 Problema e suposições

- Há `M` clientes. O cliente `i` tem dados `D_i` amostrados de uma distribuição `φ_I(i)`. A função `I` (cliente → distribuição) é **desconhecida do servidor**, e o número `K` de distribuições também.
- FL padrão: `Δθ_i = SGD(θ, D_i) − θ` e `θ ← θ + Σ_i (|D_i|/|D|)·Δθ_i`.
- **Suposição 1 (FL):** existe um `θ*` que minimiza (localmente) o risco de **todos** os clientes ao mesmo tempo. Quando isso vale, os clientes são **congruentes**; senão, **incongruentes**.
- **Suposição 2 (CFL):** existe uma partição `C = {c_1, …, c_K}` dos clientes em que cada `c` satisfaz a Suposição 1.
- **Definição 1 (bipartição correta):** `c1 ∪ c2 = c` é correta se nenhum par `(i ∈ c1, j ∈ c2)` tem a mesma distribuição.
- O artigo **não** exige convexidade nem suavidade explícita: objetivos não-convexos (redes profundas) são permitidos. A convergência do FL a um ponto estacionário é assumida de trabalhos anteriores.

#### 3.9.2 Por que o cosseno separa os clientes

Com duas distribuições, o objetivo do FL é `F(θ) = a1·R1(θ) + a2·R2(θ)`, e em um ponto estacionário `0 = a1·∇R1(θ*) + a2·∇R2(θ*)`. Há duas possibilidades:

- ambos os gradientes são zero: os clientes são congruentes;
- `∇R1(θ*) = −(a2/a1)·∇R2(θ*) ≠ 0`: são incongruentes, e os gradientes dos dois grupos têm **normas positivas e direções opostas**. O cosseno vale +1 dentro de um grupo e −1 entre grupos (caso sem ruído).

Com dados finitos há ruído, e o **Teorema 1 (Separação)** quantifica o efeito:

- **Hipótese:** em todo ponto estacionário `θ*` do FL, `‖∇R_I(i)(θ*)‖ > ‖∇R_I(i)(θ*) − ∇r_i(θ*)‖`. Em outras palavras, o gradiente empírico do cliente é uma aproximação razoável do gradiente verdadeiro. Define-se `γ_i := ‖∇R − ∇r_i‖ / ‖∇R‖ ∈ [0, 1)`.
- **Conclusão:** existe uma bipartição `(c1*, c2*)` tal que, com `H_ij = −γ_i·γ_j + √(1−γ_i²)·√(1−γ_j²)`:
  - `α_cross^max` (maior cosseno entre clientes de lados opostos) é no máximo `cos(π/(K−1))·H + sin(π/(K−1))·√(1−H²)` quando `H ≥ cos(π/(K−1))`, e no máximo 1 caso contrário;
  - `α_intra^min` (menor cosseno entre clientes de mesma distribuição) é no mínimo `min H_ij`, sobre os pares de mesma distribuição;
  - para `K = 2`: `α_cross^max ≤ max(−H_ij)` e `α_intra^min ≥ min H_ij`. Sem ruído (`γ = 0`), `H = 1` e voltamos a ±1.
- **Corolário 1:** se `α_intra^min > α_cross^max`, a bipartição `argmin_{c1∪c2=c} max_{i∈c1, j∈c2} α_ij` (Eq. 23) é **sempre correta**.
- **Gap de separação:** `g(α) = α_intra^min − α_cross^max`. Se `g > 0`, a clusterização é correta. Calcular `g` exige conhecer `I`, então ele é um diagnóstico de experimento; o servidor não o calcula.
- **Condição implantável:** `α_intra^min ≥ 1 − 2·γ_max²`, logo a bipartição é correta se **`γ_max < √((1 − α_cross^max) / 2)`**, independentemente de `K`. `γ_max` é um limite **assumido** (o artigo o chama de "hiperparâmetro interpretável"), não estimado dos dados.

O teorema é um limite de **pior caso**. Na prática `α_intra^min` é bem maior e `α_cross^max` bem menor, principalmente quando a dimensão `d` dos parâmetros é grande. Em uma simulação com `d = 100`, `M = 3K` e gradientes gaussianos, a clusterização saiu correta com probabilidade ≈ 1 até para `K > 10` e `γ_max > 1`, fora das hipóteses do teorema.

#### 3.9.3 Quando dividir: os critérios de norma

Só se divide quando as duas condições valem:

1. **Perto de um ponto estacionário do FL** (Eq. 30): `0 ≤ ‖Σ_i (|D_i|/|D|)·∇r_i(θ*)‖ < ε1`.
2. **Clientes longe do estacionário local** (Eq. 31): `max_i ‖∇r_i(θ*)‖ > ε2 > 0`.

Critério de parada (Eq. 32): se `max_i ‖∇r_i(θ*)‖ < ε2`, todos os clientes já estão perto do seu próprio ótimo, são congruentes, e o CFL devolve o modelo FL.

A intuição é a seguinte. Se os clientes são incongruentes, o ponto estacionário do FL não pode ser estacionário para cada cliente, então alguma norma individual fica longe de zero. Se são congruentes, as normas individuais também vão a zero. A Fig. 8 do artigo mostra isso em dois clientes MNIST ao longo de 1000 rodadas: no caso congruente a norma máxima converge a zero; no incongruente ela estagna ou cresce, enquanto a norma média vai a zero nos dois casos.

No notebook, `mean_norm` aproxima o termo (30) e `max_norm` aproxima (31), ambos calculados com atualizações de pesos em vez de gradientes (3.9.5).

**Garantia "pelo menos tão bom quanto o FL".** O CFL só divide depois de calcular a solução FL. Se a divisão piorar o desempenho, é possível voltar a ela. O artigo afirma isso, mas não descreve como detectar a piora.

#### 3.9.4 Algoritmos do artigo

| Alg. | Nome | O que faz |
|---|---|---|
| 1 | Bipartição ótima | Ordena todos os pares `(i, j)` por similaridade decrescente e funde os grupos que contêm `i` e `j` até restarem 2. Resolve a Eq. 33 (minimiza o maior `α` entre os dois lados) em `O(M³)`. **Equivale a *single linkage*.** |
| 2 | FL | Rodadas de FedAvg ponderado por `|D_i|/|D_c|` até `‖Σ_i (|D_i|/|D_c|)·Δθ_i‖ < ε1`. |
| 3 | CFL recursivo | Roda o FL; se `max_i ‖∇r_i‖ ≥ ε2` e `√((1 − α_cross^max)/2) > γ_max`, faz a bipartição (Alg. 1) e repete em cada metade partindo de `θ*`; senão devolve `θ*`. Termina em no máximo `K−1` divisões. |
| 4 | Novo cliente | Desce a árvore de parâmetros (abaixo) escolhendo, em cada nível, o ramo mais similar. |
| 5 | CFL prático | Usa atualizações de pesos, checa os critérios **a cada rodada** e aceita a permutação de privacidade `P`. É o que o notebook implementa (3.10). |

**Algoritmo 5 em detalhe.** Cada cliente faz `θ_i ← θ_i + P⁻¹·Δθ_c(i)` e depois `Δθ_i ← P(SGD(θ_i, D_i) − θ_i)`. O servidor, para cada cluster `c`:

1. calcula `Δθ_c = (1/|c|)·Σ_{i∈c} Δθ_i` (média simples);
2. se `‖Δθ_c‖ < ε1` e `max_i ‖Δθ_i‖ > ε2`, calcula `α_ij` (cosseno entre os `Δθ`) e a bipartição `(c1, c2)` da Eq. 33;
3. calcula `α_cross^max`;
4. divide somente se `γ_max < √((1 − α_cross^max)/2)`.

`P` é uma permutação ortonormal opcional, gerada por uma semente trocada entre os clientes.

**Árvore de parâmetros e clientes novos (seção IV-C).** O servidor mantém uma árvore em que:

- cada nó guarda um cluster e o modelo `θ*` dele;
- a raiz é o modelo FL de todos os clientes;
- cada aresta guarda os updates pré-divisão dos clientes do filho.

Um cliente novo calcula `Δθ_new = SGD(θ*_v, D_new) − θ*_v` em cada nível e desce para o ramo cujo update armazenado tem maior similaridade máxima com o dele. O caminho raiz → folha também dá ao cliente modelos de especificidade crescente; combiná-los (ensemble) é indicado como trabalho futuro. O pseudocódigo impresso do Alg. 4 tem índices inconsistentes (`v0`/`v1` num lugar, `v1`/`v2` em outro).

#### 3.9.5 Atualizações de pesos no lugar de gradientes

O teorema é sobre gradientes completos, mas na prática o servidor só recebe `Δθ` depois de `n` épocas. O artigo usa o argumento de que, para perda suave e lr baixo, o update de uma época aproxima a direção do gradiente completo (Taylor; o resto "pode ser limitado", sem cota explícita). Empiricamente, `Δθ` separa **melhor**, com menos dados e mais longe do ponto estacionário. A vantagem é não alterar o protocolo de FL.

#### 3.9.6 Privacidade e custo

- O CFL usa só o que o FL já envia (os updates).
- A permutação `P` preserva normas e cossenos, então o servidor clusteriza sem ver os updates na ordem original.
- O próprio artigo reconhece um novo vazamento: o servidor aprende **quão parecidos** os clientes são. Não há análise formal de privacidade nem experimentos com privacidade diferencial ou compressão de updates; os dois aparecem só como trabalho futuro. O artigo cita mecanismos como o secure aggregation como forma de evitar vazamento por inversão de modelo.
- Custo no servidor: matriz `M × M` e `O(M³)` por bipartição, considerado desprezível.

#### 3.9.7 Experimentos do artigo

| Experimento | Configuração | Resultado |
|---|---|---|
| Label-swap, MNIST e CIFAR-10 | `M = 20`, `K = 4`, partição aleatória de tamanho igual, cada cluster troca 2 rótulos, CNNs, 3 épocas locais | `g(α)` cresce com o tamanho dos dados: MNIST precisa de ~20 pontos por cliente e CIFAR de ~500. A separação correta aparece em ~10 rodadas de FL. `Δθ` separa melhor que gradientes. |
| Congruente × incongruente | MNIST, 2 clientes, 1000 rodadas | Confirma os critérios de norma (30)/(31). |
| CIFAR-10 "permuted labels" | `M = 20`, `K = 4`, uma permutação aleatória de rótulos por cluster, CNN de 5 camadas, 3 épocas, batch 100 | O FL estaciona em ~20% nas primeiras 50 rodadas. Divisões nas rodadas 50, 100 e 150 levam a ~60%, mais que o dobro do FL. |
| AG News | 120.000 artigos, 4 tópicos, 20 sub-corpora (1 tópico cada), LSTM de 2 camadas, previsão da próxima palavra | Divisões nas rodadas 30, 60 e 90 recuperam os 4 tópicos. Perplexidade < 36, contra 42 do FL. |

O artigo **não informa**: lr, momentum, valores usados de `ε1`/`ε2`/`γ_max`, número de repetições ou barras de erro. Também não compara com baselines de aprendizado multitarefa federado, apenas com o FL.

#### 3.9.8 Como escolher ε1 e ε2 (recomendação do artigo)

1. **`ε1`** deve ser "tão pequeno quanto as restrições de tempo permitirem", porque a qualidade da separação melhora monotonicamente perto do ponto estacionário. Regra prática: `ε1 ≈ (1/10)·max_t ‖Δθ_c‖`, um décimo da maior norma média de update observada.
2. **`ε2`** deve refletir o número de clientes e/ou o conhecimento prévio sobre a heterogeneidade dos dados. Quanto menor, mais provável que a população seja dividida. O artigo obteve bons resultados com **`ε2 ∈ [ε1, 10·ε1]`**.

No notebook, `EPS_2 / EPS_1 = 4`, dentro dessa faixa. A regra de `ε1` daria 0.03–0.04, abaixo do que o ruído do SGD permite atingir, então o notebook usa `EPS_1 = 0.2`, o menor valor testado que divide em todas as seeds dentro de 80 rodadas (D-015). As normas dependem de lr, épocas e arquitetura, então os valores não são portáveis entre setups.

#### 3.9.9 Limitações (declaradas ou evidentes)

- A garantia vale para (aproximações de) gradientes em um ponto estacionário. O artigo não discute mínimos locais nem pontos de sela.
- O limite do teorema é de pior caso e frouxo. `γ_max` é assumido, não estimado.
- Assume que **todos** os clientes de um cluster participam em **toda** rodada. Amostragem parcial não é tratada, e é a lacuna que o StoCFL ataca.
- A passagem de gradientes para `Δθ` é heurística (sem cota explícita).
- Só compara com o FL, sem baselines de aprendizado multitarefa federado.
- Clientes adversários, privacidade diferencial, compressão e clientes que saem do sistema não são analisados.

#### 3.9.10 Posicionamento frente a outros métodos

- **Custo de comunicação do CFL:** cresce no máximo linearmente com o número de divisões, e só depois que a solução FL foi atingida.
- **MOCHA** (Smith et al.): modela a similaridade entre clientes por uma matriz de correlação, com otimização biconvexa alternada. Só serve para objetivos convexos e escala mal.
- **Corinzia e Buhmann:** rede Bayesiana com inferência variacional. Lida com modelos não-convexos, mas é cara porque os modelos dos clientes são refinados sequencialmente.
- **Ghosh et al.** (precursor do IFCA): agrupa por distância `l2` em vez de cosseno. Segundo o artigo, só funciona com riscos convexos e mínimos bem separados, não distingue o caso congruente do incongruente (divide clientes mesmo no non-IID clássico) e decide agrupar já após a primeira rodada.
- **CFL:** não altera o protocolo de FL, não precisa de `K`, aceita objetivos não-convexos, decide de forma adaptativa se deve dividir e traz garantias sobre a qualidade da clusterização.

### 3.10 Mapa artigo ↔ notebook

O notebook implementa o **Algoritmo 5**, sem a permutação opcional `P`. Até 2026-11-04 ele tinha simplificações e acréscimos próprios, corrigidos pela D-014 em [decisoes.md](decisoes.md). A tabela mostra onde ele segue o artigo e o que mudou.

| Elemento | Artigo | Notebook / `fl_devices.py` | Consequência |
|---|---|---|---|
| Critério de divisão | `‖Δθ_c‖ < ε1` e `max‖Δθ_i‖ > ε2` e `γ_max < √((1−α_cross^max)/2)` | `mean_norm < EPS_1` e `max_norm > EPS_2` e `GAMMA_MAX < √((1−α_cross^max)/2)` (célula 9), mais `len(idc) > 1` | **Segue o artigo.** `len(idc) > 1` só garante que os dois lados da bipartição existam (Definição 1). O notebook original não tinha a checagem de `γ_max` e exigia `len(idc) > 2` e `c_round > 20`. |
| Algoritmo de bipartição | Alg. 1: ordem decrescente de `α`, fundindo até restarem 2 (≡ *single linkage*; minimiza o maior `α` entre os lados) | `Server.cluster_clients` transcreve o Alg. 1 ([fl_devices.py:130](../projetos/clustered-federated-learning/fl_devices.py#L130)) | **Segue o artigo.** Atinge o ótimo da Eq. 33 em todas as matrizes testadas. O notebook original usava *complete linkage*. Com `g(α) > 0` os dois dão o mesmo resultado, porque qualquer linkage acerta (Corolário 1). Com `g(α) ≤ 0` eles divergem, e a garantia do artigo não vale: em matrizes sintéticas, o *complete* acertou os grupos verdadeiros mais vezes (652 contra 447 de 1391), porque o Alg. 1 tende a isolar um único cliente. |
| Agregação | Alg. 2 pondera por `|D_i|/|D_c|`; Alg. 5 usa `1/|c|` | Média uniforme (`reduce_add_average`) | Consistente com o Alg. 5. |
| Quando divide | Alg. 3: só depois do FL convergir. Alg. 5: checa a cada rodada. | Checa a cada rodada | **Segue o Alg. 5.** A proximidade do ponto estacionário depende só de `EPS_1`: com `EPS_2` baixo, as divisões podem sair cedo demais (nas rodadas 3 e 4, com `EPS_2 = 0.5`). |
| Otimizador local | `SGD(θ, D)`: SGD com minilotes, função só de `θ` e `D` (Eq. 1); lr e momentum não informados | `SGD(lr=0.1)`, um otimizador por cliente, sem momentum e sem decaimento | **Segue o artigo.** O notebook original usava `momentum=0.9`, com buffers que persistiam entre rodadas (`dW` ~1,8× maior e cosseno ~0.86 com os buffers zerados), e decaimento ×0.99 por rodada, que levava `mean_norm` abaixo de `EPS_1` mais cedo. |
| Similaridade | Cosseno entre `Δθ` (Eq. 47) | `pairwise_angles` entre `dW` | OK. |
| Árvore de parâmetros / Alg. 4 | Árvore com cache dos updates pré-divisão; novos clientes descem a árvore | `server.model_cache`: lista plana de `(ids, pesos, acurácias)`. **Sem árvore e sem clientes novos.** | Não há como atribuir um cliente novo a um cluster. Está no [backlog](backlog.md). |
| Permutação de privacidade `P` | Opcional | Ausente | Sem proteção; irrelevante para simulação. |
| Escolha do modelo final | Fallback para o FL se a divisão piorar | Células 11–12 escolhem, por cliente, o modelo de maior acurácia **na mesma validação usada para reportar** | Viés otimista leve nos ganhos reportados (~10%). Não é um procedimento do artigo. |
| Participação | Todos os clientes do cluster em toda rodada | `frac = 1.0` | Consistente. |
| Dados e setup | Label-swap/permutação em MNIST e CIFAR-10, AG News, `M = 20`, 3 épocas, batch 100 | **EMNIST** (62 classes), Dirichlet α = 1, rotação 180°, `M = 10`, 1 época, batch 128, 80 rodadas | O notebook **não reproduz nenhum experimento do artigo**; EMNIST, Dirichlet, rotação e 80 rodadas não aparecem lá. |
| `ε1`, `ε2` | Regra: `ε1 ≈ max‖Δθ_c‖/10`, `ε2 ∈ [ε1, 10·ε1]` | 0.2 e 0.8 (razão 4) | `ε2` dentro da faixa. `ε1` acima da regra de bolso, porque ela nunca dispara nesse cenário (3.9.8). |

---

## 4. StoCFL: Stochastic Clustered Federated Learning (Zeng et al.)

Artigo: *Zeng, Hu, Liu, Yu, Wang, Xu. "StoCFL: A stochastically clustered federated learning framework for Non-IID data with dynamic client participation", Neural Networks 187 (2025) 107278 (arXiv:2303.00897; a v1 de 2023 se chamava "Stochastic Clustered Federated Learning").* Teoria, experimentos e hiperparâmetros em 4.15; correspondência com o código em 4.16; como reproduzir em 4.17.

### 4.1 O que o algoritmo faz

O StoCFL é **aglomerativo (bottom-up)** e funciona com **participação parcial**: só `num_per_round` clientes por rodada.

**Indisponibilidade opcional (dropout com retorno, `--drop`).** Em qualquer cenário sem divisão pelo CFL (a divisão exige todos os clientes em toda rodada, 4.2) e desligada por padrão (`--drop 0` não muda nada, nem o sorteio). Com `--drop > 0`, a cada rodada um cliente disponível cai com probabilidade `drop` e fica fora `L ~ U{1, …, drop_rounds}` rodadas; na rodada seguinte à ausência ele volta e não pode cair de novo (processo em 4.8; decisões em D-032). Quem está fora **não é sorteado**: os `num_per_round` clientes são sorteados só entre os disponíveis, e, se houver menos disponíveis que `num_per_round`, participam todos. Se não houver nenhum, a rodada é pulada (a partição é gravada e o treino não roda). O resto do algoritmo não muda: `Ψ` continua sendo calculado uma vez na âncora, quem volta usa o `Ψ` guardado e recebe os modelos atuais, e o cliente que está fora continua no seu cluster e conta no centro dele. O efeito esperado é um **atraso curto** na observação dos clientes, e não foi medido no ARI ([plano](planos/plano-dropout-stocfl.md), seção 2).

**Clientes desbalanceados e memória limitada (opcionais; D-118, D-120).** Desligados por padrão, nos três cenários, e só com `--dirichlet_alpha` ou `--label_groups` (sem a rotação):
- **Tamanhos desbalanceados (`--tam_min`, `--tam_max`).** Na geração das partições, cada cliente fica com `n_i ~ U{tam_min, …, tam_max}` amostras, sorteadas da fatia que a partição lhe dá, o que mantém a distribuição de rótulos dele (e o gabarito do `--label_groups`).
- **Memória limitada (`--memoria_kib`, `--fracao_memoria`).** A memória para as imagens de treino é o **único gargalo** do cliente: computação, épocas, armazenamento e o tamanho do modelo são ilimitados, e o cliente guarda o dataset inteiro. O orçamento é `memoria_kib · 1024 · fracao_memoria` bytes, com cada imagem contada em uint8 e sem o rótulo (784 B no MNIST, 3.072 B no CIFAR). Com 520 KiB e 0,5, são 266.240 bytes: **339 imagens no MNIST e 86 no CIFAR**. Em cada rodada, cada cliente sorteado carrega **uma única amostra** de `m_i = min(n_i, limite)` imagens, sem reposição, e treina todas as épocas, do modelo do cluster e do global, só com ela. A amostra muda de rodada para rodada e depende só de `(seed, rodada, cliente)`.
- **`Ψ` com memória limitada (`--psi_dados`).** `inteiro` (padrão): o gradiente sobre o dataset inteiro, carregado em lotes que cabem no orçamento; dá o mesmo `Ψ` de sempre (é a única exceção ao "uma amostra por rodada", porque é um gradiente, sem passo de treino, calculado uma vez). `amostra`: o `Ψ` sai só da amostra da rodada em que o cliente é observado (na reancoragem do CFL tardio, da amostra da rodada da reancoragem).
- **FedAvg ponderado (`--fedavg_ponderado`).** Com `1`, o modelo global e o de cada cluster são a média dos modelos treinados ponderada por `m_i`, o nº de imagens com que cada cliente treinou na rodada (sem memória limitada, `m_i = n_i`). O padrão é `1` com `--memoria_kib` e `0` sem ela, que mantém os pesos iguais do código e do artigo e deixa as execuções antigas idênticas bit a bit (4.12 #10).

**Fase 0, inicialização.**
- Cada cliente começa como um cluster sozinho: `cluster(i) = {i}`.
- `anchor` (âncora) = pesos iniciais do modelo. **Nunca muda.**
- `gmodel` (modelo global) = cópia da âncora.

**Fase 1, representação do cliente (feita uma única vez por cliente).**
Na primeira vez que um cliente é sorteado, ele calcula, no modelo âncora e sem treinar, o gradiente da perda em todo o seu dataset, e devolve o vetor normalizado
`ψ_i = Normalize(∇ℓ(anchor; D_i))`, o `Ψ` do artigo. Esse vetor resume a distribuição de dados do cliente: clientes com a mesma distribuição produzem `ψ` quase paralelos. Como **todos usam o mesmo ponto fixo**, os `ψ` de clientes observados em rodadas diferentes continuam comparáveis. É isso que permite clusterizar com amostragem estocástica, diferente do CFL, que precisa de todos ao mesmo tempo.

**Fase 2, clusterização estocástica (toda rodada).**
1. Sorteia `S_r` (clientes da rodada; com `--drop > 0`, só entre os disponíveis) e agrupa esses clientes pelo cluster atual.
2. Centro de cada cluster amostrado = **média dos `ψ` de todos os seus membros** (Eq. 2 do artigo), não só dos sorteados na rodada.
3. Calcula o cosseno entre as direções de todos os pares de clusters amostrados.
4. Percorre os pares em ordem **decrescente** de similaridade: se `cos > τ`, **funde** os dois clusters; no primeiro par que não passa de `τ`, para.
   - Como a fusão é transitiva, o resultado equivale a ***single-linkage* com limiar τ** entre os clusters amostrados na rodada: `A~B` e `B~C` juntam `A,B,C` mesmo que `cos(A,C) < τ`.
   - Medido nos `Ψ` guardados, sem treino ([hipótese da divisão](estudos/hipotese-stocfl-divisao-cfl.md), seção 6): no cluster gigante do Dirichlet (`τ = 0.8`, `m = 100%`, 192 clientes em média com `α = 0.5`), 97% dos pares de membros têm cosseno ≤ `τ`, e metade é negativa. Entre rodadas há um segundo efeito: o cosseno entre centros é a média dos cossenos entre membros dividida por `√(ρ_A·ρ_B)`, com `ρ = ‖centro‖² ≤ 1`, então um cluster espalhado atrai clientes cujo cosseno médio com os membros fica bem abaixo de `τ` (seção 3.3 da hipótese).
5. No cenário `stocfl`, clusters **só se fundem, nunca se dividem**: um erro de fusão é permanente. Os cenários com CFL (`cfl` e `stocfl_cfl_tardio`, 4.2) acrescentam a divisão (`DivisaoCFL`).

Ao longo das rodadas, clusters de clientes com a mesma distribuição vão se juntando, e o número de clusters converge para o nº de distribuições reais (se `τ` estiver bem calibrado).

**Fase 3, otimização bi-nível (só se `--train 1`).** Para cada cliente sorteado:
- **Modelo do cluster:** treina o modelo do seu cluster com
  `loss = CE + (μ/2)·‖w − gmodel‖²` (termo proximal estilo FedProx, puxando o modelo do cluster para o global; μ é o λ do artigo).
- **Modelo global:** treina o `gmodel` com CE pura, com todos os clientes partindo do mesmo `gmodel` da rodada (FedAvg, como no artigo).
- Servidor: `gmodel ← média dos globais treinados`; `modelo[k] ← média dos modelos treinados pelos membros sorteados do cluster k`.
- Cluster sem modelo ainda recebe uma cópia de `ω₀` (`anchor`), como na inicialização do artigo (`ω₀ = θ₁ = ⋯ = θ_N`). A cópia é feita só quando o cluster é sorteado, para não ocupar memória com `N` modelos.

### 4.2 Ponto de entrada e cenários

O código do StoCFL, do CFL isolado e da combinação deles vive em [projetos/StoCFL/](../projetos/StoCFL/README.md) (D-103), com um só ponto de entrada, [pipelines/executar_pipeline.py](../projetos/StoCFL/pipelines/executar_pipeline.py), e um `--cenario`. Os três cenários usam o mesmo servidor e o mesmo treino e só diferem em quatro flags internas ([cenarios.py](../projetos/StoCFL/stocfl/cenarios.py)), que continuam com os nomes do script antigo `StoCFL-FCC+CFL-split.py`:

| `--cenario` | `--split` | `--stocfl` | `--after_split` | `--split_from` | O que faz | Pasta de logs termina em |
|---|---|---|---|---|---|---|
| `stocfl` | 0 | 1 | `none` | 0 | O StoCFL sozinho (FCC + treino bi-nível). Com `--train 0`, só a clusterização (FCC). | `-nosplit-time-...` |
| `cfl` | 1 | 0 | `none` | 0 | O CFL sozinho (D-097): um cluster com todos os clientes na rodada 0, nenhuma fusão, e o critério de norma do CFL divide. | `-cflonly-time-...` |
| `stocfl_cfl_tardio` | 1 | 1 | `reanchor` | 20 | O StoCFL agrupa sozinho nas rodadas 0 a R − 1; da rodada R em diante, o CFL pode dividir os clusters que o StoCFL encadeou (D-098). Com `--split_from 0`, o CFL age desde a rodada 0. | `-split-reanchor-from20-time-...` |

Dar uma flag que contradiz o cenário é um erro; no `stocfl_cfl_tardio`, só `--after_split` e `--split_from` podem mudar (`none`, `reanchor` ou `cannot_link`; qualquer rodada R). A combinação precisa de `--eps1` e `--eps2` (CFL), de todos os clientes em toda rodada (`--num_per_round = --n`, sem `--drop`) e de `--train 1`.

**Cenários de dados** (todos com qualquer dos três cenários do algoritmo): Rotated MNIST (`--dataset mnist`, `k` rotações, padrão 4), Rotated CIFAR-10 (`--dataset cifar`, `k = 2`), MNIST, CIFAR-10 (desde a D-121) ou CIFAR-100 com rótulos Dirichlet (`--dirichlet_alpha`, `k = 1`), e grupos de rótulos com gabarito (`--label_groups 1`: MNIST e CIFAR-10 em 4 grupos de classes, CIFAR-100 em `k` grupos de superclasses, com a mistura `--mix`). Detalhes em 4.7 e 4.9.

**Removidos na D-103:** `StoCFL-FCC.py` (cenários `fskewed`, `lskewed`, `shifted`, `rotated` só de clusterização), `StoCFL-FEMNIST.py` (FEMNIST, LEAF), `fedscale/` e `leaf/`, com os Trainers e as partições que só eles usavam. O que eles faziam, a clusterização sem treino, é `--cenario stocfl --train 0`. Os experimentos do artigo que dependiam deles (Shifted, FEMNIST, Hybrid) deixam de ser reproduzíveis com este repositório; o histórico do git guarda o código (até o commit anterior à D-103). O `StoCFL-FCC+CFL.py` e o `StoCFL-FCC+CFL-split.py` viraram o `ServidorStoCFL` e a `DivisaoCFL`, com **um só laço** em vez de três cópias; os registros antigos desta seção (4.11 e 4.12) citam os nomes de antes, e o [mapa dos nomes](../projetos/StoCFL/README.md#mapa-dos-nomes-antigos-para-os-novos-d-103) traduz cada um.

### 4.3 Grafo de chamadas (`executar_pipeline.py`)

```text
__main__                                                    pipelines/executar_pipeline.py
 ├─ ler_argumentos()                                        argumentos.py:78
 │   ├─ criar_parser() → args  (--cenario, --n, --com_round, ..., --drop, --dirichlet_alpha, --label_groups, --mix, --split_from,
 │   │                          --tam_min, --tam_max, --memoria_kib, --fracao_memoria, --psi_dados, --fedavg_ponderado, ...)
 │   ├─ aplicar_cenario(args)    preenche split, stocfl, after_split, split_from   cenarios.py:30
 │   ├─ args.k = --k (padrão: 4 mnist, 2 cifar, 1 cifar100)
 │   ├─ args.fedavg_ponderado = --fedavg_ponderado (padrão: 1 com --memoria_kib, 0 sem)
 │   └─ validar(args)            combinações aceitas (n % k, drop, divisão, label_groups, dirichlet_alpha, mix, tamanhos, memória)   argumentos.py:100
 └─ executar_pipeline(args)                                 pipeline.py:61
     ├─ fixar_sementes(args.seed)                           sementes.py:8
     ├─ sufixo_do_cenario(args)  → _k{k}, _a{α}, _lg, _m{mix}, _u{tam_min}-{tam_max}   pipeline.py:21
     ├─ args.root = caminhos.dir_dados_brutos(dataset) ; args.save_dir = caminhos.dir_particoes(dataset, n, seed, sufixo)
     ├─ [--process 1] gerar_particoes(args)                 dados/__init__.py:9
     │    ├─ [--tam_min] sortear_tamanhos(n, tam_min, tam_max, seed) → n_i   dados/tamanhos.py:9
     │    ├─ MNISTRotacionado / CIFAR10Rotacionado .gerar_particoes     dados/rotacao.py:11, :45
     │    ├─ MNISTDirichlet / CIFAR10Dirichlet / CIFAR100Dirichlet .gerar_particoes   dados/dirichlet.py:35, :58, :78
     │    │    ├─ particionar_dirichlet → hetero_dir_partition (fedlab)  dados/dirichlet.py:13
     │    │    └─ [--tam_min] reduzir_ao_tamanho(partição, n_i, seed)   dados/tamanhos.py:15
     │    └─ grupos_de_rotulos.gerar_particoes_mnist | _cifar10 | _cifar100   dados/grupos_de_rotulos.py:52, :73, :94
     │         └─ fatias_misturadas ; [--tam_min] reduzir_ao_tamanho(fatias, n_i, seed)
     ├─ modelo = MODELO_POR_DATASET[dataset]()   MLPMnist | CNNCifar10 | CNNCifar100
     ├─ treinador = TreinadorClientes(modelo, args)  (ou TreinadorClientesNaGPU com --gpu_server 1)   treino.py:32, :179
     │    └─ [--memoria_kib] limite = limite_de_imagens(dataset, memoria_kib, fracao_memoria)   memoria.py:19
     ├─ nome_da_pasta_de_logs(args, sufixo) ; os.makedirs ; Logger("StoCFL", .../rotated_{dataset}.log) ; registrar os argumentos   pipeline.py:40
     ├─ ServidorStoCFL(modelo, cuda, treinador, args)       servidor.py:38   (cria Disponibilidade, DivisaoCFL e os pesos do FedAvg)
     └─ .executar()                                         servidor.py:80
          ├─ [--memoria_kib] registrar_memoria → memoria.pkl  servidor.py:325   (lê o n_i de todos: tamanhos_dos_clientes)
          └─ para cada rodada:
              ├─ _sortear_clientes                          servidor.py:143
              │    ├─ [--drop > 0] disponibilidade.avancar() → disponivel[c]       disponibilidade.py:24
              │    │     ├─ log "Round r/T, unavailable [...]" e availability.pkl
              │    │     └─ random.sample(disponíveis, min(num_per_round, nº de disponíveis))
              │    └─ [--drop 0]   random.sample(clientes, num_per_round)
              ├─ treinador.observar(nao_observados, ancora, rodada)  treino.py:90
              │     ├─ [sem --memoria_kib] obter_lotes(id, obbs)   treino.py:55  (lê o disco só na 1ª vez; depois, lotes em memória)
              │     ├─ [--psi_dados inteiro] obter_lotes(id, min(obbs, limite))   (o dataset inteiro, em lotes que cabem)
              │     ├─ [--psi_dados amostra] amostrar_da_rodada(id, rodada)   treino.py:80   (a amostra da rodada)
              │     └─ calcular_psi(treinador, ancora, lotes)   treino.py:14
              ├─ atualizar_cosseno_psi (só com clientes novos)   servidor.py:342
              ├─ [--stocfl 1] centro_do_cluster (média dos ψ de todos os membros)   similaridade.py:33
              │    └─ fundir_clusters                       servidor.py:220
              │         ├─ matriz_de_cossenos (ou _em_bloco com gpu_server) → ordenar_pares   similaridade.py:10, :23, :38
              │         └─ unir(a, b)                       servidor.py:263
              │  [--stocfl 0, rodada 0] unir(0, i) para todo i   (o CFL isolado: um cluster com todos)
              ├─ registrar_particao (log + assert)          servidor.py:311
              ├─ [--train 1, rodada sem participantes] accuracy.pkl recebe {"cluster": [], "global": [], ...}; sem treino
              └─ [--train 1, com participantes] _treinar_rodada     servidor.py:159
                    ├─ treinador.treinar(cids, modelos_dos_clusters, modelo_global, rodada) → (..., amostras)   treino.py:108
                    │     ├─ [sem --memoria_kib] obter_lotes(id, batch_size) ; [--memoria_kib] amostrar_da_rodada(id, rodada)
                    │     │    → memoria.sortear_amostra(n_i, limite, seed, rodada, id)   memoria.py:24   (uma amostra para os dois treinos)
                    │     ├─ _treinar_com_termo_proximal (cluster, com μ)   treino.py:149
                    │     └─ _treinar_sozinho (global)                      treino.py:133
                    ├─ atualizacoes[cid] = dW (modelo treinado − modelo do cluster)
                    ├─ modelo_global ← fedavg(globais, pesos)  ;  modelo_do_cluster[k] ← fedavg(treinados do cluster k, pesos)
                    │    pesos_do_fedavg(amostras): nº de imagens de cada cliente com --fedavg_ponderado 1; senão, iguais
                    ├─ avaliar_por_classe (avaliacao.py:5; perda e acurácia como no evaluate do fedlab, mais o recall e a precisão por classe)
                    │    com treinador.obter_lotes_de_teste(⌊cid·k/n⌋)   treino.py:66
                    └─ avaliar_clientes                       servidor.py:354  (accuracy_clients.pkl)
                 depois do treino (a divisão exige --train 1):
                 ├─ divisao.normas_dos_clusters(atualizacoes)   divisao_cfl.py:58   (norms.pkl, desde a rodada 0)
                 └─ [--split 1 e rodada >= --split_from] divisao.passo_de_divisao(rodada, normas, atualizacoes)   divisao_cfl.py:74
                       ├─ candidato (stocfl 0, ou menor cosseno de ψ ≤ τ) e critério (‖média dW‖ < ε1 e max ‖dW_i‖ > ε2)
                       ├─ bipartir (Algoritmo 1 do CFL)       divisao_cfl.py:24
                       ├─ dividir(c, lado1, lado2)            divisao_cfl.py:107
                       └─ [--after_split reanchor] reancorar(rodada)   divisao_cfl.py:126   (observar(todos, ancora, rodada))
```

### 4.4 Funções do servidor (`ServidorStoCFL`) e da divisão (`DivisaoCFL`)

Linhas referentes a [servidor.py](../projetos/StoCFL/stocfl/servidor.py) e [divisao_cfl.py](../projetos/StoCFL/stocfl/divisao_cfl.py).

| Método | Linha | O que faz |
|---|---|---|
| `ServidorStoCFL.__init__` | [servidor.py:38](../projetos/StoCFL/stocfl/servidor.py#L38) | Inicializa clusters unitários, `psi = {}`, `modelo_do_cluster = {}`, `modelo_global`, `ancora` (= pesos iniciais), `disponibilidade` (`Disponibilidade`, 4.8; só avança com `--drop > 0`), a `DivisaoCFL` e `pesos_do_fedavg(amostras)`: os `m_i` como tensor float32 com `--fedavg_ponderado 1`, e senão os pesos iguais de antes (`None` na CPU, `torch.ones` na GPU). Com `--gpu_server 1`, `modelo_global`, `ancora` e os pesos vão para a GPU. |
| `executar` | [:80](../projetos/StoCFL/stocfl/servidor.py#L80) | Laço de rodadas (fases 1–3 de 4.1, mais o passo do CFL) e os registros em `args.dir`. Rodada sem participantes: não treina, mas grava a partição e uma entrada vazia em `accuracy.pkl`. Com `--memoria_kib`, chama `registrar_memoria` antes da rodada 0. |
| `_sortear_clientes` | [:143](../projetos/StoCFL/stocfl/servidor.py#L143) | Com `--drop > 0`, chama `disponibilidade.avancar()` e sorteia os `num_per_round` só entre os disponíveis; com `--drop 0`, sorteia entre todos. |
| `_treinar_rodada` | [:159](../projetos/StoCFL/stocfl/servidor.py#L159) | Fase 3: treino bi-nível (`treinar(..., rodada)`, que devolve também os `m_i`), FedAvg do global e de cada cluster sorteado com `pesos_do_fedavg(m_i)`, avaliação (cada modelo uma vez por teste, D-074) e `avaliar_clientes`. Devolve `{cliente: dW}`. |
| `agrupar_por_cluster(clientes, itens)` | [:294](../projetos/StoCFL/stocfl/servidor.py#L294) | Agrupa `itens` (os modelos treinados, ou os `m_i`) pelo cluster atual de cada cliente. Retorna `(ids_de_cluster_presentes, listas)` em ordem crescente de id. |
| `fundir_clusters(clusters, centros)` | [:220](../projetos/StoCFL/stocfl/servidor.py#L220) | Calcula o cosseno entre pares, grava `cos_rec.log`, funde pares com `cos > τ` em ordem decrescente e para no primeiro que não passa de `τ`. Com ≤ 1 cluster sorteado não faz nada. Uma fusão que junta clientes separados por uma divisão é registrada como `remerge` e, com `cannot_link`, é pulada. |
| `unir(i, j)` | [:263](../projetos/StoCFL/stocfl/servidor.py#L263) | Union-find com relabel imediato. (a) Se `i` já foi absorvido nesta rodada (`i ∉ membros_do_cluster[i]`), redireciona para o cluster atual do cliente `i`; idem `j`. (b) Mantém o **menor id**. (c) **Modelo:** se `\|C_i\| < \|C_j\|` e `j` tem modelo, `i` herda o modelo de `j` (o cluster maior "vence"); caso contrário `i` mantém o seu. (d) Move membros, esvazia `j` e apaga o modelo de `j`. |
| `registrar_particao` | [:311](../projetos/StoCFL/stocfl/servidor.py#L311) | Reescreve `cluster_rec.log` com a partição atual e faz `assert` de que todos os clientes estão em exatamente um cluster. |
| `registrar_memoria` | [:325](../projetos/StoCFL/stocfl/servidor.py#L325) | Só com `--memoria_kib`: grava o `memoria.pkl` (orçamento, limite de imagens, `--psi_dados` e o `n_i` de cada cliente, 4.10) e uma linha `Memory:` no log. |
| `atualizar_cosseno_psi(rodada, motivo)` | [:342](../projetos/StoCFL/stocfl/servidor.py#L342) | Recalcula a matriz `n × n` dos cossenos entre os `Ψ` observados (NaN nos outros) e a acrescenta ao `psi_cos.pkl`. |
| `avaliar_clientes` | [:354](../projetos/StoCFL/stocfl/servidor.py#L354) | Acurácia do modelo do cluster de cada cliente no teste do grupo dele, e do global em cada grupo; reaproveita os testes da rodada. |
| `DivisaoCFL.normas_dos_clusters(dW)` | [divisao_cfl.py:58](../projetos/StoCFL/stocfl/divisao_cfl.py#L58) | `‖média dW‖`, `max ‖dW_i‖` e o menor cosseno de `Ψ` de cada cluster com 2+ membros que treinaram na rodada. |
| `DivisaoCFL.passo_de_divisao` | [:74](../projetos/StoCFL/stocfl/divisao_cfl.py#L74) | Candidatos, critério do CFL, bipartição (`bipartir`) e aceitação por `γ_max`; depois, `reancorar` se `--after_split reanchor`. Devolve o resumo da `timeline.pkl`. |
| `DivisaoCFL.dividir` / `reancorar` | [:107](../projetos/StoCFL/stocfl/divisao_cfl.py#L107), [:126](../projetos/StoCFL/stocfl/divisao_cfl.py#L126) | Aplica uma divisão aceita (o lado com o cliente `c` fica com o id `c`, o outro com o menor id dos seus clientes; os dois herdam o modelo do pai) e recalcula a âncora e o `Ψ` de todos. |

### 4.5 Estado do servidor e invariantes

| Estrutura | Tipo | Significado |
|---|---|---|
| `membros_do_cluster` | `dict[int, list[int]]` | `cluster_id → ids dos clientes`. Clusters mortos ficam com lista vazia. |
| `cluster_do_cliente` | `list[int]` | `cliente → cluster_id` atual. |
| `psi` | `dict[int, Tensor1D]` | Representação ψ de cada cliente já observado; **imutável** depois de calculada, exceto na reancoragem do CFL (`--after_split reanchor`), que a recalcula para todos. |
| `ancora` | `Tensor1D` | Pesos iniciais; fixa, exceto na reancoragem do CFL, em que vira o modelo global treinado. |
| `modelo_global` | `Tensor1D` | Modelo global (FedAvg dos clientes sorteados; ponderado por `m_i` com `--fedavg_ponderado 1`). |
| `modelo_do_cluster` | `dict[int, Tensor1D]` | Modelo de cada cluster (criado sob demanda). |
| `disponibilidade` | `Disponibilidade` | Estado de disponibilidade dos `N` clientes (`ausencia_restante`, `em_retorno`) e gerador próprio. Só avança com `--drop > 0`, e não guarda nada do algoritmo de clusterização. |
| `psi_cos`, `psi_cos_log` | `ndarray n × n`, lista | Cossenos entre os `Ψ` (NaN para os não observados) e o histórico gravado no `psi_cos.pkl`. |
| `divisao.separadas`, `divisao.proibidas` | `ndarray bool n × n` | Pares de clientes postos em lados opostos por uma divisão aceita, e pares que não podem voltar a se fundir (só `cannot_link`). |
| `divisao.eventos` | `dict` | `splits`, `remerges`, `blocked` e `reanchors`, gravados no `split_events.pkl`. |

Os modelos circulam como **vetores 1-D serializados** (`SerializationTool.serialize_model`) e são carregados num `nn.Module` com `deserialize_model`.

**Invariantes**, para preservar ao modificar o código:
1. O id de um cluster vivo é o **menor id de cliente** entre seus membros, e um cluster vivo `k` sempre contém o cliente `k`. O teste `i not in membros_do_cluster[i]` em `unir` depende disso. A divisão do CFL a preserva: o lado com o cliente `c` fica com o id `c`, e o outro com o menor id dos seus clientes, cujo cluster está vazio.
2. A soma dos tamanhos dos clusters é igual a `client_num` (verificado em `registrar_particao`).
3. Sem divisão do CFL, o nº de clusters é monotonicamente **não crescente**. Com ela, as divisões o aumentam.
4. `psi[i]` é calculado uma vez, a partir da mesma `ancora`, enquanto não houver reancoragem.
5. Todo cluster sorteado na rodada, e todo cluster com mais de um membro, contém só clientes já observados, isto é, com `psi` calculado. Só clusters sorteados se fundem, e todo cliente sorteado é observado antes da fusão; por indução, nenhum cluster unido tem membro sem `psi`. Verificado em 2026-11-04 por esse argumento e por simulação com o código de `unir`, `agrupar_por_cluster` e `fundir_clusters` (5 seeds × 40 rodadas, zero violações). `centro_do_cluster` depende disso para encontrar o `psi` de todos os membros. A invariante deixa de valer se um dia houver fusão de clusters não sorteados ou cliente sem observação (por exemplo, ao implementar clientes novos). **Com `--drop > 0` ela continua valendo**, porque o sorteio entre os disponíveis só muda quem é sorteado, e todo sorteado é observado antes da fusão; um cliente indisponível não é observado nem funde, e fica no seu cluster. Verificado em 2026-11-09 com execuções pequenas (`--drop 0.3`, `n = 40`): em cada rodada, todo membro de cluster com mais de um cliente já tinha sido sorteado, e as chaves de `psi.pkl` (que o `-split` já não grava; hoje, as linhas não NaN do `psi_cos.pkl`) eram exatamente a união dos participantes.

### 4.6 O treinador (`treino.py`): os "clientes"

O `TreinadorClientes` herda de `fedlab.SerialTrainer` e simula **todos os clientes** com um único `nn.Module` (`self._model`), recarregando os pesos de cada cliente antes de calcular o `Ψ` ou treinar. Serve para MNIST, CIFAR-10 e CIFAR-100 (lê as partições gravadas em `args.save_dir`, qualquer que seja o cenário de dados). Interface que o `ServidorStoCFL` espera:

| Membro | Uso |
|---|---|
| `client_num` | nº total de clientes (atributo do `SerialTrainer`) |
| `observar(ids, ancora, rodada) → [ψ]` | Fase 1 (a `rodada` só é usada com `--psi_dados amostra`) |
| `calcular_psi(treinador, ancora, lotes) → Ψ` | função do módulo, usada por `observar`: gradiente normalizado na âncora, sem treino |
| `treinar(ids, modelos_dos_clusters, modelo_global, rodada) → (modelos_dos_clusters_treinados, globais_treinados, amostras)` | Fase 3; `amostras[i]` é o nº de imagens com que o cliente treinou, o peso dele no FedAvg ponderado |
| `_treinar_com_termo_proximal(parametros, modelo_global, lotes)` | treino com termo proximal `0.5·μ·‖w−w_g‖²` |
| `_treinar_sozinho(parametros, lotes)` | treino local simples |
| `obter_lotes_de_teste(grupo)` | avaliação (só com `--train 1`) |
| `obter_lotes(id, tamanho_do_lote, tipo)` | os lotes de um cliente (ou de um teste), lidos do disco uma vez e guardados em memória |
| `limite` | com `--memoria_kib`, quantas imagens cabem no orçamento (`memoria.limite_de_imagens`); `None` sem a flag |
| `obter_conjunto(id)`, `tamanhos_dos_clientes()` | o `ConjuntoDeDados` do cliente, lido do disco uma vez, e o `n_i` de todos |
| `amostrar_da_rodada(id, rodada) → (lotes, índices)` | com `--memoria_kib`: a amostra da rodada (`memoria.sortear_amostra`), em lotes de `batch_size` |
| `amostras_da_rodada` | com `--memoria_kib`: `{cliente: índices}` da última rodada treinada |

Usa `SGD(lr=args.lr)` **sem momentum** (`self.otimizador`, sem estado, então compartilhar não causa problema). O `TreinadorClientesNaGPU` (`--gpu_server 1`, D-066) devolve os modelos treinados e os `Ψ` na GPU, sem a cópia para a CPU que o `SerializationTool` faz.

**Cache de lotes** ([treino.py:55](../projetos/StoCFL/stocfl/treino.py#L55), D-049). `obter_lotes(id, tamanho_do_lote, tipo)` guarda em `self.lotes_em_memoria`, por `(id, tamanho_do_lote, tipo)`, a lista de lotes `(dados, rótulos)` que o `DataLoader` do particionador produz, e `observar`, `treinar` e `obter_lotes_de_teste` passam a usá-la. O arquivo de cada cliente e de cada teste é lido **uma vez por execução**; antes, era relido e reempilhado a cada chamada (duas vezes por cliente sorteado por rodada no treino, e duas vezes por cluster avaliado no teste). Como os arquivos não mudam durante a execução e o `DataLoader` não embaralha, os lotes são sempre os mesmos, e os resultados ficam idênticos bit a bit. Os lotes ficam na CPU e vão para a GPU a cada uso. Custo: a memória dos dados usados (~190 MB para o MNIST com `--dirichlet_alpha`, em que cada imagem está num só cliente; ~750 MB por 240 clientes de 1.000 amostras no Rotated MNIST com `k = 4`, e ~3 GB com `k = 16`). Testes em `tests/test_cache_de_lotes.py`.

A observação é **um único gradiente** em todo o dataset do cliente, acumulado por lotes, então o tamanho do lote não muda o resultado (diferença de ~1e-8 no teste). O modelo fica em modo `eval`, para que um dropout do modelo não torne `Ψ` aleatório: o artigo define `Ψ` como função de `D`, sem mencionar dropout.

**Memória limitada** ([treino.py:80](../projetos/StoCFL/stocfl/treino.py#L80), D-118, D-120). Com `--memoria_kib`, o `treinar` sorteia **uma amostra por cliente na rodada**, com `amostrar_da_rodada(id, rodada)`, e a usa nos dois treinos (cluster e global). Os índices vêm de `memoria.sortear_amostra(n_i, limite, seed, rodada, id)` (4.8): até `limite` posições, sem reposição, **em ordem crescente**, e os lotes são os de um `DataLoader` sem embaralhar sobre um `Subset` do conjunto. Com isso, um cliente que cabe inteiro (`n_i ≤ limite`) treina exatamente nos mesmos lotes de `obter_lotes`, e um limite que cabe todos dá o mesmo resultado, bit a bit, da execução sem `--memoria_kib` (verificado em 4.11). O `observar` usa, com `--psi_dados inteiro`, `obter_lotes(id, min(obbs, limite))`, o dataset inteiro em lotes que cabem no orçamento; com `--psi_dados amostra`, a mesma `amostrar_da_rodada(id, rodada)` do treino daquela rodada. O conjunto de cada cliente fica guardado em `conjuntos_em_memoria`, ao lado dos lotes de `lotes_em_memoria` (o `Ψ` inteiro usa os dois, então os dados de um cliente ficam duas vezes na memória da simulação). Testes em `tests/test_memoria_e_tamanhos.py`.

### 4.7 Dados (`dados/`) e modelos (`modelos/`)

Os particionadores geram, com `--process 1`, um arquivo `data{cid}.pkl` (um `ConjuntoDeDados`) por cliente em `save_dir/train/` e um `data{g}.pkl` por grupo em `save_dir/test/`. Depois, `ParticionadorBase.carregar_lotes(id, tamanho_do_lote, tipo)` faz `torch.load` **do disco a cada chamada** e cria um `DataLoader` **sem shuffle** (`tamanho_do_lote=None` = um lote com o dataset inteiro); o `TreinadorClientes` só o chama uma vez por cliente e por teste e guarda os lotes em memória (4.6). A leitura também entende os arquivos gravados antes da D-103, em que a classe se chamava `datasets.BaseDataset` ([dados/conjunto.py](../projetos/StoCFL/stocfl/dados/conjunto.py)).

| Classe ou função | Onde | Geração |
|---|---|---|
| `ConjuntoDeDados` | `dados/conjunto.py` | Dataset trivial `(x, y)` em memória (era `BaseDataset`). |
| `ParticionadorBase` | `dados/conjunto.py` | Lê as partições de `save_dir`; as classes abaixo herdam dela e só acrescentam a geração. |
| `MNISTRotacionado` | `dados/rotacao.py` | `gerar_particoes(angulos, fatias)`: para cada ângulo (o pipeline passa `k` ângulos igualmente espaçados, `360·i/k`; padrão {0, 90, 180, 270}), faz `random_slicing` do MNIST inteiro em `fatias` partes IID. Cliente `cid = índice_do_ângulo·fatias + fatia`. Teste: 1 arquivo por ângulo. |
| `CIFAR10Rotacionado` | `dados/rotacao.py` | Igual, com ângulos {0, 180}, normalização `(0.5, 0.5, 0.5)`, baixa o CIFAR-10. |
| `MNISTDirichlet`, `CIFAR10Dirichlet`, `CIFAR100Dirichlet` | `dados/dirichlet.py` | `gerar_particoes(n, alpha, seed)` (com `--dirichlet_alpha`): **rótulos non-IID, sem rotação**. O do CIFAR-10 (D-121) é o do CIFAR-100 com as 10 classes, com a normalização `(0,5; 0,5; 0,5)`. Divide o treino inteiro entre os `n` clientes com `particionar_dirichlet` e grava um só teste, o conjunto de teste inteiro (`test/data0.pkl`), no mesmo formato de arquivos; por isso o pipeline exige `k = 1`. |
| `particionar_dirichlet(rotulos, n, α, seed, tamanho_minimo=50, num_classes=10)` | `dados/dirichlet.py` | Para cada classe, sorteia proporções `~ Dir(α)` entre os `n` clientes, com o balanceamento do FedLab (cliente que já passou de `amostras/n` não recebe mais), e repete até todo cliente ter `tamanho_minimo` amostras (`hetero_dir_partition` do `fedlab` 1.2.1, o mesmo algoritmo do `DirichletPartitioner` usado pelo D-PRIDE). Semeia o `np.random` global com a `seed` e **restaura o estado** ao sair, então é determinística por `(α, seed)` e não muda o resto da execução. **Não limita as tentativas**: com `α` pequeno pode demorar ou não terminar (com `n = 240` e `tamanho_minimo = 50`, `α` = 0.5 e 1.0 terminam; `α = 0.1` não foi testado aqui, e a regra do D-PRIDE falha nele; [plano](planos/plano-dropout-treino-stocfl.md), seção 4). Testes em `tests/test_dirichlet_e_avaliacao.py`. |
| `gerar_particoes_mnist`, `_cifar10`, `_cifar100` e `fatias_misturadas` | `dados/grupos_de_rotulos.py` | `--label_groups 1` (D-061, D-092, D-093, D-095): grupos de classes com gabarito. O cliente `cid` fica no grupo `⌊cid·k/n⌋` e recebe uma fatia IID das amostras de treino das classes do grupo. MNIST e CIFAR-10: 4 grupos `GRUPOS_DE_CLASSES` ({0,1,2}, {3,4}, {5,6}, {7,8,9}); CIFAR-100: `k` blocos contíguos de `20/k` superclasses. Com `--mix q`, uma fração `q` das amostras de cada grupo vai para todos os clientes (`fatias_misturadas`). |
| `sortear_tamanhos(n, tam_min, tam_max, seed)`, `reduzir_ao_tamanho(fatias, tamanhos, seed)` | `dados/tamanhos.py` | `--tam_min` e `--tam_max` (D-118): `sortear_tamanhos` dá `n_i ~ U{tam_min, …, tam_max}` a cada cliente, e `reduzir_ao_tamanho` sorteia `n_i` amostras da fatia do cliente, na ordem em que estavam (lista ou dicionário `{cliente: índices}`). Os geradores Dirichlet e de grupos de rótulos recebem `tamanhos=None` e só reduzem quando ele é dado; sem as flags, a partição é a mesma. Geradores próprios (`random.Random("tamanhos-{seed}")` e `"reduzir-{seed}"`), sem consumir o global. Se a fatia de algum cliente tiver menos que `n_i` amostras, levanta `ValueError` (diminua `--tam_max` ou `--n`): com `n = 240`, as fatias do `--label_groups` no MNIST têm de ~189 a ~311 amostras e as do Dirichlet a partir de 51. |

Cada grupo de rotação usa **as mesmas 60.000 (ou 50.000) imagens**, só que rotacionadas e com outra partição aleatória. Por cliente: MNIST tem `60000 / (n/k)` amostras (`k = 4` por padrão) e CIFAR tem `50000 / (n/2)`. Com `--dirichlet_alpha`, cada imagem vai para um só cliente e os tamanhos variam (média `60000 / n`; os números das 20 partições de `n = 240` estão em 4.11). Com `--label_groups`, os clientes do mesmo grupo diferem em no máximo uma amostra, mas os grupos têm tamanhos diferentes (no MNIST, os de 3 classes têm de 55% a 64% mais amostras que os de 2), e isso pesa no FedAvg ponderado (4.12 #10).

| Modelo | Arquivo | Arquitetura | Usado em |
|---|---|---|---|
| `MLPMnist` | [modelos/linear.py](../projetos/StoCFL/stocfl/modelos/linear.py) | MLP 784→2048→10 + `log_softmax` (CE sobre log_softmax é equivalente) | MNIST (todos os cenários de dados) |
| `CNNCifar10` | [modelos/cnn.py:6](../projetos/StoCFL/stocfl/modelos/cnn.py#L6) | conv5(6)→pool→conv5(16)→pool→120→10 | CIFAR-10 (rotação e grupos de classes) |
| `CNNCifar100` | [modelos/cnn.py:29](../projetos/StoCFL/stocfl/modelos/cnn.py#L29) | conv3(32)→pool→conv3(64)→pool→conv3(128)→pool→256→100, sem BatchNorm (D-071) | CIFAR-100 |

Os nomes anteriores eram `SimpleLinear`, `CNN_CIFAR10` e `CNN_CIFAR100`. A ordem de criação das camadas, que define a inicialização dos pesos para uma mesma semente, não mudou.

### 4.8 Similaridade, avaliação, disponibilidade e sementes

| Função | Onde | Uso |
|---|---|---|
| `Disponibilidade(n, drop, rodadas, seed).avancar()` | [disponibilidade.py:24](../projetos/StoCFL/stocfl/disponibilidade.py#L24) | Processo de disponibilidade dos clientes, com retorno (dropout, [plano](planos/plano-dropout-stocfl.md) e D-032). `avancar()` é chamado uma vez por rodada e devolve `disponivel[c]` para os `n` clientes: cada cliente disponível cai com probabilidade `drop` e fica fora `L ~ U{1..rodadas}` rodadas; a rodada seguinte à ausência é de retorno (disponível, sem sorteio), então a ausência consecutiva nunca passa de `rodadas`. Gerador próprio (`random.Random("drop-{seed}")`), sem `torch` e sem consumir o gerador global; com `drop = 0` devolve todos disponíveis sem sorteio. Valida `0 ≤ drop < 1` e `rodadas ≥ 1` (`ValueError`). Disponibilidade média `1 / (1 + d·ℓ)`, com `ℓ = (L_max + 1)/2` (0,645 com `d = 0,1` e `L_max = 10`). Usado pelo `ServidorStoCFL` (`self.disponibilidade`, 4.4). Testes: `../../.venv/bin/python -m unittest discover -s tests -t . -v`, a partir de `projetos/StoCFL/`. |
| `cosseno(a, b)` | [similaridade.py:5](../projetos/StoCFL/stocfl/similaridade.py#L5) | Cosseno (eps=1e-6). **Métrica de similaridade usada.** |
| `matriz_de_cossenos(vetores)` | [:10](../projetos/StoCFL/stocfl/similaridade.py#L10) | Matriz triangular superior de `cosseno`, em float32 na CPU (o caminho do servidor sem `--gpu_server`). |
| `matriz_de_cossenos_em_bloco(vetores)` | [:23](../projetos/StoCFL/stocfl/similaridade.py#L23) | Matriz completa dos cossenos num produto de matrizes, em float64, no dispositivo dos vetores (a GPU com `--gpu_server 1`). Também calcula o `psi_cos.pkl` e o cosseno dos `dW` do CFL. |
| `centro_do_cluster(psi, membros)` | [:33](../projetos/StoCFL/stocfl/similaridade.py#L33) | Centro do cluster: média dos `ψ` de todos os membros (Eq. 2). |
| `ordenar_pares(matriz, ids, decrescente)` | [:38](../projetos/StoCFL/stocfl/similaridade.py#L38) | Converte a matriz em `{"a,b": sim}` com os **ids de cluster** e devolve as chaves ordenadas. |
| `avaliar_por_classe(modelo, criterio, lotes)` | [avaliacao.py:5](../projetos/StoCFL/stocfl/avaliacao.py#L5) | Devolve `(perda, acurácia, recall, precisão)`, com `perda` e `acurácia` calculadas como no `evaluate` do FedLab (perda somada sobre os lotes, acertos / total; idênticas bit a bit, conferido no teste e na regressão), `recall[c]` = acertos da classe `c` / amostras de `c` (`None` se o teste não tem `c`) e `precisão[c]` = acertos de `c` / previsões `c` (`None` se o modelo não previu `c`). Uma só passada pelo teste. Com o `recall`, a `precisão` e a distribuição de rótulos de um cliente ou cluster dá para calcular a acurácia, a precisão e o F1 ponderados por essa distribuição, que o teste global balanceado não mede (D-045, D-121). Até a D-121 chamava-se `avaliar_com_recall` e não devolvia a precisão; a perda, a acurácia e o recall não mudaram (conferido bit a bit). |
| `fixar_sementes(seed)` | [sementes.py:8](../projetos/StoCFL/stocfl/sementes.py#L8) | Seeds de torch/cuda/numpy/random. |
| `BYTES_POR_IMAGEM`, `orcamento_em_bytes`, `limite_de_imagens` | [memoria.py:11](../projetos/StoCFL/stocfl/memoria.py#L11) | Memória limitada (D-118): bytes de uma imagem em uint8 (784 no MNIST, 3.072 no CIFAR-10/100), o orçamento `int(memoria_kib · 1024 · fracao_memoria)` e o nº de imagens que cabem (339 e 86 com 520 KiB e 0,5). |
| `sortear_amostra(n, limite, seed, rodada, cliente)` | [memoria.py:24](../projetos/StoCFL/stocfl/memoria.py#L24) | Índices da amostra do cliente na rodada: todos (`range(n)`) se `n ≤ limite`; senão, `limite` posições sem reposição, em ordem crescente, com um gerador próprio `random.Random("amostra-{seed}-{rodada}-{cliente}")`. Não depende da ordem dos clientes nem consome o gerador global, então uma execução retomada sorteia o mesmo. Sem torch. |

O `evaluate_fairness`, o `evaluate_personalization` (quebrado), o `MnistRotated`, o `dt` (alternativa MGDA) e o resto do MGDA (`quadprog`, `optim_lambdas`, que exigiam `cvxopt`) do `functional.py` antigo foram removidos na D-103.

### 4.9 Variáveis e impacto no resultado

#### Hiperparâmetros do algoritmo

| Variável | Papel | Aumentar | Diminuir |
|---|---|---|---|
| `--tau` (τ) | Limiar de cosseno para fundir clusters. **É o principal parâmetro de clusterização.** | Menos fusões, **mais clusters**. Se for alto demais, clientes da mesma distribuição ficam separados e cada cluster tem poucos dados. | Mais fusões, **menos clusters**. Se for baixo demais, distribuições diferentes se fundem de forma **irreversível**. Casos limites do artigo: τ = −1 junta tudo num cluster só (com μ > 0 equivale ao FedProx; com μ = 0, ao FedAvg) e τ = 1 nunca funde (cada cliente é um cluster; com μ > 0 equivale ao Ditto). |
| `--mu` (μ/λ) | Peso do termo proximal `(μ/2)‖w_cluster − gmodel‖²`. | Modelos de cluster mais próximos do global: mais compartilhamento entre clusters, menos personalização. μ→∞ faz cluster = global. | Clusters mais independentes; μ=0 é o CFL convencional (FedAvg puro dentro de cada cluster). Bom quando os grupos são muito diferentes e têm dados suficientes. No artigo, o melhor μ depende do cenário (Tabela 4 em 4.15.6): 0.05 em Rotated/Shifted, e 10 no patológico, onde μ pequeno derruba a acurácia para 24–38%. |
| `--num_per_round` | Clientes por rodada. | Mais clusters comparados por rodada: a clusterização converge mais rápido e as direções médias ficam menos ruidosas; custo maior. | Convergência lenta; um cluster só se funde quando membros dele e do outro são sorteados juntos. |
| `--com_round` | Nº de rodadas. | Mais chances de observar todos os clientes e concluir as fusões; mais treino. | Pode terminar com clientes nunca observados (continuam como clusters unitários). |
| `--obbs` | Lote usado só para acumular o gradiente de `Ψ` (`None` = dataset inteiro). Não muda o resultado; serve para caber na memória. | — | — |
| `--lr` | lr do SGD de treino. | Treino mais rápido ou instável. | O inverso. |
| `--epochs` | Épocas locais no treino do cluster e do global. | Mais progresso por rodada, mais *client drift*. | O inverso. |
| `--batch_size` | Batch do treino local. Omitir o argumento (`None`) dá batch cheio, que é o que o artigo usa no Rotated MNIST. | Menos passos por época. | Mais passos e mais ruído. |
| `--train` | `0` = só clusterização; `1` = também treina. | — | — |
| `--drop` | `d`: probabilidade de um cliente disponível cair em cada rodada, em `[0, 1)` (dropout com retorno, 4.1). `0` (padrão) desliga tudo, inclusive o gerador de disponibilidade. | Mais clientes indisponíveis por rodada e **atraso maior** na observação deles. Só com `num_per_round` grande o nº de participantes cai de fato (simulação do [plano](planos/plano-dropout-stocfl.md): `m = 100%`, `d = 0,1`, `L_max = 10` dá 157,5 participantes em vez de 240). Quem tem ausências longas participa menos. Medido (4.11): na clusterização sem treino, só **atrasa** a rodada estável, com ARI final igual (D-037); com treino e rótulos Dirichlet, não muda o modelo global, muda menos de meio ponto a acurácia ponderada dos modelos de cluster, atrasa a convergência de 2 a 7 rodadas e, com `num_per_round` grande, deixa mais clusters e menores (D-055). | Menos quedas; `0` volta ao comportamento sem dropout. |
| `--drop_rounds` | `L_max`: cada ausência dura `L ~ U{1, …, L_max}` rodadas (um sorteio por queda). Padrão `1`. Não confundir com `--tau`, que é o limiar de cosseno. | Ausências mais longas e disponibilidade média menor: `1 / (1 + d·(L_max + 1)/2)`. | `1`: toda ausência dura uma rodada. Só tem efeito com `--drop > 0`. |
| `--memoria_kib` | Memória do cliente em KiB (D-118; padrão `None`, sem limite). Com ela, cada cliente treina cada rodada numa única amostra de até `memoria_kib · 1024 · fracao_memoria` bytes de imagens em uint8 (4.1). Só com `--dirichlet_alpha` ou `--label_groups`. Liga por padrão o `--fedavg_ponderado`. | Mais imagens por rodada; acima de `max n_i` imagens, igual ao treino sem limite. | Menos imagens por rodada para os clientes grandes: menos passos locais e mais ruído. Os clientes com `n_i ≤ limite` não mudam. |
| `--fracao_memoria` | Fração da memória para as imagens de treino (padrão `0.5`), em `(0, 1]`. | Como aumentar `--memoria_kib`. | O inverso. |
| `--psi_dados` | Com `--memoria_kib`: `inteiro` (padrão) calcula o `Ψ` no dataset inteiro, em lotes que cabem no orçamento (o mesmo `Ψ` de sempre); `amostra` o calcula só na amostra da rodada em que o cliente é observado, e o `Ψ` fica mais ruidoso nos clientes grandes. | — | — |
| `--fedavg_ponderado` | `1` pondera o FedAvg do global e de cada cluster pelo nº de imagens com que cada cliente treinou na rodada (`m_i`); `0`, pesos iguais (D-120). Padrão: `1` com `--memoria_kib`, `0` sem ela. | — | — |

**Como escolher τ na prática:** rode com `--train 0` e veja `cos_rec*.log`, que lista os pares de clusters ordenados por similaridade. Escolha τ no "vão" entre as similaridades intragrupo (altas) e intergrupo (baixas). Valores do artigo: `0.5` (Rotated/Shifted/Hybrid), o padrão dos scripts, e `0.55` e `0.60` (FEMNIST/FedCelebA). A ablação do artigo (cenário com 8 clusters reais, rotação × rótulos) mostra o efeito: `τ > 0.76` separa por feature **e** label, e `τ < 0.67` separa só por label e ignora a rotação. Um τ maior dá clusters mais finos (4.15.6). Com rótulos non-IID por Dirichlet (`--dirichlet_alpha`) **não há vão**: o nº de clusters cresce de forma contínua com `τ`, e o `τ` da simulação do dropout com treino (0.84683) foi escolhido por Monte Carlo contra um gabarito construído (4.11, D-046).

#### Variáveis de cenário e infraestrutura

| Variável | Efeito |
|---|---|
| `--cenario` | `stocfl`, `cfl` ou `stocfl_cfl_tardio` (D-103): fixa `--split`, `--stocfl`, `--after_split` e `--split_from` (4.2). Obrigatório. |
| `--n` | Nº de clientes. Precisa ser divisível por `k` (4 no mnist por padrão, 2 no cifar). Mais clientes = menos dados por cliente = ψ mais ruidoso. Faz parte do nome do diretório de dados. |
| `--dataset` | `mnist` define `MLPMnist` e `k = 4` por padrão (rotações {0,90,180,270}); `cifar` define `CNNCifar10` e `k = 2` (rotações {0,180}; ou `k = 4` com `--label_groups`, ou `k = 1` com `--dirichlet_alpha`); `cifar100` define `CNNCifar100` e `k = 1` (Dirichlet; ou `k` grupos de superclasses com `--label_groups`). |
| `--k` | Nº de grupos de rotação (D-029). Default 4 (mnist) ou 2 (cifar), que mantêm os nomes antigos de dados e logs. No mnist, outro `k` gera `k` ângulos igualmente espaçados (`k = 8`: 0°, 45°, ...) e acrescenta `_k{k}` à pasta de dados e `-k{k}` à pasta de logs. No cifar só vale 2. Exige `n % k == 0`. |
| `--dirichlet_alpha` | `α` do Dirichlet: **rótulos non-IID, sem rotação** (`MNISTDirichlet`, `CIFAR10Dirichlet` e `CIFAR100Dirichlet`, 4.7). Padrão `None`, que mantém a partição por rotação, sem nenhuma mudança (regressão V7 em 4.11). Exige `--k 1` e `α > 0`, com qualquer dos três datasets (o CIFAR-10 desde a D-121), e não combina com `--label_groups`. `α` menor = clientes com menos classes (maior classe com ~43% das amostras do cliente com `α = 0.5` e ~32% com `α = 1.0`, contra 10% no IID). Acrescenta `_a{α}` à pasta de dados e `-a{α}` à de logs. Não há gabarito de grupos: o nº de clusters é resultado, e o `τ` vira um botão de granularidade ([plano](planos/plano-dropout-treino-stocfl.md), seção 4). |
| `--label_groups` | `1` dá rótulos non-IID por grupos disjuntos de classes, com gabarito: o cliente `cid` fica no grupo `⌊cid·k/n⌋` e recebe uma fatia IID das amostras de treino das classes do grupo, e o teste do grupo `g` tem as amostras de teste dessas classes. No `mnist`, `k = 4` grupos {0,1,2}, {3,4}, {5,6} e {7,8,9} (`gerar_particoes_mnist`, D-061). No `cifar`, o CIFAR-10 sem rotação com os mesmos 4 grupos e `--k 4` (`gerar_particoes_cifar10`, D-095; o `k = 2` padrão continua sendo o Rotated CIFAR-10). No `cifar100`, `k` divisor de 20 grupos de superclasses, em blocos contíguos de `20/k` superclasses (`gerar_particoes_cifar100`, D-092): com `k = 4`, 25 classes por grupo; com `k = 20`, uma superclasse (5 classes). Não combina com `--dirichlet_alpha`. Pastas `rotated_mnist_<n>_<seed>_lg`, `rotated_cifar_<n>_<seed>_k4_lg` e `rotated_cifar100_<n>_<seed>_k<k>_lg`. |
| `--mix` | Com `--label_groups 1`, a mistura `q` em `(0, 1]` (D-093; padrão 0). As amostras de cada grupo são embaralhadas: uma fração `1 − q` vai em fatias IID para os clientes do grupo, e o resto é espalhado por igual entre todos os `n` clientes (`fatias_misturadas`). Cada amostra continua sendo usada uma vez. Com grupos de tamanho igual, cada cliente fica com `1 − q + q/k` das amostras do próprio grupo; `q = 0` são os grupos disjuntos (bit a bit iguais aos da D-061 e da D-092), e `q = 1` são clientes IID, sem grupos. O teste de cada grupo não muda. Pastas com `_m<q>`. |
| `--stocfl` | `0` roda o CFL isolado (D-097; padrão 1): todos os clientes vão para um cluster na rodada 0, o StoCFL não funde mais nada e todo cluster com 2+ membros é candidato do CFL, sem o filtro de `τ` (que não é usado). O critério, a divisão, o treino e a avaliação não mudam. Exige `--split 1` e `--after_split none`, porque sem fusões as variantes não fazem diferença. A pasta de logs termina em `-cflonly`. Os `Ψ` continuam observados na rodada 0, só para o `psi_cos.pkl`. |
| `--split_from` | O CFL tardio (D-098; padrão 0, que faz o mesmo de antes): nas rodadas 0 a R − 1, o StoCFL agrupa sozinho e o `passo_de_divisao` não roda; a partir da rodada R (contada do 0), o CFL pode dividir os clusters com algum par de `Ψ` de cosseno ≤ `τ`. As normas continuam gravadas desde a rodada 0. Exige `--split 1`, `--stocfl 1` e `0 < R < com_round`. A pasta de logs ganha `-from<R>` depois da variante. |
| `--gpu_server` | `1` deixa na GPU os vetores do servidor (`Ψ`, modelos de cluster e global, `ΔW`, FedAvg e cossenos), e os cossenos entre centros viram um produto de matrizes em float64, em vez do laço `matriz_de_cossenos` em float32 na CPU. Padrão `0`, que mantém o código anterior. Não é idêntico bit a bit ao `0` (D-066; verificação em 4.11). Exige GPU. |
| `--seed` | Seeds e **partição dos dados** (está no `save_dir`; no Dirichlet, a seed também semeia o particionador). Sem default: precisa ser passado. |
| `--process` | `1` gera as partições (rodar uma vez por combinação dataset/n/seed). Padrão `0`: as partições já gravadas são reaproveitadas. |
| `--tam_min`, `--tam_max` | Clientes desbalanceados (D-118): cada cliente fica com `n_i ~ U{tam_min, …, tam_max}` amostras da sua fatia (`dados/tamanhos.py`, 4.7). Vão juntos, com `1 ≤ tam_min ≤ tam_max`, e só com `--dirichlet_alpha` ou `--label_groups`. Acrescentam `_u{tam_min}-{tam_max}` à pasta de dados (gerar com `--process 1`) e `-u{tam_min}-{tam_max}` à de logs. |

#### Defaults

| Argumento | Default | Observação |
|---|---|---|
| `n`, `com_round`, `num_per_round`, `seed`, `batch_size` | — | sem default (obrigatórios na prática, menos `batch_size`, que, omitido, dá batch cheio) |
| `lr` | 0.1 | |
| `epochs` | 5 | |
| `mu` | 0.05 | |
| `tau` | 0.5 | |
| `obbs` | None | lote do gradiente do `Ψ`; omitido, é o dataset inteiro |
| `train` | 1 | `0` só clusteriza |
| `dataset` | `cifar` | `mnist`, `cifar` ou `cifar100` |
| `process` | 0 | |
| `drop`, `drop_rounds` | 0.0, 1 | |
| `dirichlet_alpha` | None | |
| `label_groups`, `mix` | 0, 0.0 | |
| `eps1`, `eps2` | None | obrigatórios com divisão (`cfl` e `stocfl_cfl_tardio`) |
| `gamma_max` | 0.5 | |
| `gpu_server` | 0 | |
| `tam_min`, `tam_max` | None | sem tamanhos desbalanceados |
| `memoria_kib`, `fracao_memoria`, `psi_dados` | None, 0.5, `inteiro` | sem limite de memória |
| `fedavg_ponderado` | None | vira 1 com `--memoria_kib` e 0 sem ela |

"—" indica argumento sem default (obrigatório na prática).

### 4.10 Saídas e logs

Cada execução cria `logs/runs-split-.../` (em `projetos/algoritmos/logs/`, ver `caminhos.py`) com `os.makedirs`.

| Arquivo | Conteúdo |
|---|---|
| `rotated_{dataset}.log` | Log principal: argumentos, clientes por rodada, acurácia por cluster e global, divisões do CFL e a linha `timeline` de cada rodada. `client id this round` lista só os **participantes** (com `--drop > 0`: os disponíveis sorteados, que podem ser menos que `num_per_round` ou nenhum, e então a lista é `[]`). Com `--drop > 0`, cada rodada ganha antes dela a linha `Round {r}/{T}, unavailable [...]`. |
| `cluster_rec.log` | **Partição atual** (reescrito toda rodada). |
| `cos_rec.log` | Pares de clusters da **última** rodada com fusão possível, ordenados por cosseno (não existe no `cfl`, que nunca funde). |
| `cluster.pkl` | Lista com a partição de cada rodada (uma entrada por rodada, inclusive na rodada sem participantes). É gravada **antes** da divisão do CFL, então a partição dela tem `clusters_after` clusters. |
| `accuracy.pkl` | Lista por rodada de `{"cluster": [acc de cada cluster amostrado], "global": [acc do modelo global no teste do grupo de cada cluster], "cluster_recall": [...], "global_recall": [...]}`. As chaves de recall (desde 2026-11-10, D-045) têm, na mesma ordem de `cluster`, uma lista com o recall de cada classe no mesmo teste (`avaliar_por_classe`, 4.8), e as chaves `cluster_precision` e `global_precision` (desde 2026-11-27, D-121), a precisão de cada classe, com `None` nas classes que o modelo não previu. A ordem é a dos clusters sorteados em ordem crescente de id, a mesma das linhas `Round r, Cluster c` do log, que trazem o id. Na rodada sem participantes (só com `--drop > 0`), a entrada tem as quatro listas de acurácia e de recall vazias (sem as chaves de precisão). Só com `--train 1`. |
| `availability.pkl` | Só com `--drop > 0`: lista, por rodada, dos ids (`int`, em ordem crescente) dos clientes **indisponíveis**, no mesmo estilo do `cluster.pkl`. É a série de disponibilidade da execução. |
| `timeline.pkl` | Por rodada, o que o StoCFL e o CFL fizeram (D-071): `stocfl` (`ran`, `clients`, `observed`, `clusters_before`, `clusters_after`), `cfl` (`ran`, `candidates` = clusters candidatos, `fired` = critério disparado, `accepted`, `rejected`, `reanchor`) e `clusters_end` (depois da divisão). A mesma informação sai numa linha `timeline` do log. |
| `accuracy_clients.pkl` | Por rodada, a acurácia do modelo do cluster de cada cliente no teste do grupo dele e a do global em cada grupo, com o recall (`cluster_recall`, `global_recall`) e, desde a D-121, a precisão por classe (`cluster_precision`, `global_precision`) (só com `--train 1`). |
| `norms.pkl` | Por rodada, as normas do critério do CFL (`‖média ΔW‖`, `max ‖ΔW_i‖`) e o menor cosseno de `Ψ` de cada cluster de 2+ (só com `--train 1`; gravadas desde a rodada 0, mesmo antes de `--split_from`). |
| `split_events.pkl` | As divisões aceitas e rejeitadas, com os lados e o `α_cross^max`, as refusões (fusões que juntam clientes separados por uma divisão), as fusões bloqueadas e as reancoragens. |
| `psi_cos.pkl` | Os cossenos entre os `Ψ` na observação de clientes novos e depois de cada reancoragem (matriz `n × n`, NaN nos clientes ainda não observados). **Não existe `psi.pkl`:** o `-split.py` já não o gravava (~6,5 MB por cliente em toda rodada) e o pipeline unificado também não (D-103). |
| `memoria.pkl` | Só com `--memoria_kib`, gravado uma vez antes da rodada 0: `{"memoria_kib", "fracao_memoria", "orcamento_bytes", "bytes_por_imagem", "limite", "psi_dados", "tamanhos"}`, com o `n_i` de cada cliente em `tamanhos`. A amostra de cada rodada não é gravada: é `memoria.sortear_amostra(n_i, limite, seed, rodada, cid)`, determinística, e o nº de imagens com que o cliente treina é sempre `min(n_i, limite)`. O log ganha uma linha `Memory:` com o limite, os tamanhos e quantos clientes passam do limite. |

Avaliação: cada cluster amostrado é testado no conjunto de teste do grupo do seu **primeiro membro** (`⌊cid·k/n⌋`). O modelo global é testado no mesmo conjunto, o que permite comparar a especialização do cluster com o modelo global.

**Nome da pasta de logs:** `runs-split-rotated-{dataset}-n{n}-p{m}-seed{seed}-lambda{mu}[-k{k}][-a{α}][-lg][-m{q}][-u{tam_min}-{tam_max}][-drop{d}-r{L_max}][-mem{KiB}-f{fração}-psi{inteiro|amostra}][-fedavgpond|-fedavgiguais]-tau{τ}{variante}-time-{MM-DD-HH:MM:SS}`, com a variante `-nosplit` (`stocfl`), `-cflonly` (`cfl`) ou `-split-{after_split}` (`stocfl_cfl_tardio`, com `-from{R}` no fim). O `-k{k}` só aparece com `k` diferente do padrão (D-029), o `-a{α}` só com `--dirichlet_alpha` (por exemplo `-k1-a0.5`; a pasta de dados correspondente é `rotated_mnist_240_<seed>_k1_a0.5`), o `-lg` e o `-m{q}` com `--label_groups` e `--mix`, o `-u{tam_min}-{tam_max}` com os tamanhos desbalanceados, o `-drop{d}-r{L_max}` só com `--drop > 0` e o `-mem…` com `--memoria_kib`. O FedAvg só aparece no nome quando foge do padrão: `-fedavgpond` com `--fedavg_ponderado 1` sem memória limitada, e `-fedavgiguais` com `--fedavg_ponderado 0` e memória limitada. A pasta traz o `τ` e os segundos, então execuções com `τ` diferente no mesmo minuto não se misturam (o script anterior, `StoCFL-FCC+CFL.py`, tinha a hora só até o minuto e não trazia o `τ`, e os notebooks esperavam o minuto mudar). Os notebooks e os orquestradores procuram as pastas por este padrão: ele não mudou na D-103.

### 4.11 Como rodar

> **Nomes antigos nos registros desta seção.** As verificações e os resultados datados abaixo foram feitos com os scripts de antes da D-103 (`StoCFL-FCC+CFL.py` e `StoCFL-FCC+CFL-split.py`, `trainer.py`, `functional.py`...). Os resultados continuam valendo: o pipeline novo foi conferido contra o script antigo, bit a bit, nos três cenários (D-103; no fim desta seção). Os nomes de arquivos, funções e variáveis dos textos datados são os antigos; o [mapa](../projetos/StoCFL/README.md#mapa-dos-nomes-antigos-para-os-novos-d-103) traduz cada um, e os comandos de `python StoCFL-FCC+CFL.py ...` valem como `python pipelines/executar_pipeline.py --cenario stocfl ...`.

**Notebooks.** Ficam em `projetos/algoritmos/notebooks/`, por tema, com o índice em [notebooks/README.md](../projetos/algoritmos/notebooks/README.md) (D-085). Cada um acha a pasta `projetos/algoritmos/` (a que tem `logs/` e `notebooks/`) subindo a partir da pasta de trabalho e passa a trabalhar nela; os dados vêm de `datasets/`, na raiz do repositório (D-116). Assim, roda aberto da própria pasta, da raiz do repositório ou de `logs/notebooks-executados/`. São versionados sem saídas, e as cópias executadas ficam em `projetos/algoritmos/logs/notebooks-executados/`, fora do git. A exceção é o `memoria-d121.ipynb`, que tem também uma cópia executada versionada em `notebooks/executados/clusterizacao/`, com os gráficos gravados em HTML para abrir no nbviewer (D-130). **Divergência (2026-12-05, D-135):** o comando de regeneração dessa cópia ([notebooks/README.md](../projetos/algoritmos/notebooks/README.md)) chama o `jupyter nbconvert`, que não está no `pyproject.toml` da D-132 nem, portanto, no `.venv` criado por ele; até o `nbconvert` entrar nas dependências, a cópia é regenerada com `uv run --no-sync --with nbconvert jupyter nbconvert ...`.

```bash
cd projetos/StoCFL
../../.venv/bin/python pipelines/executar_pipeline.py --cenario stocfl \
    --n 200 --com_round 200 --num_per_round 20 --batch_size 50 \
    --lr 0.1 --epochs 5 --mu 0.05 --tau 0.5 --seed 0 \
    --dataset cifar --process 1
# 1ª execução: --process 1 gera datasets/rotated_{dataset}_{n}_{seed}/ (na raiz do repositório)
# execuções seguintes com o mesmo dataset/n/seed: --process 0
```

Os outros dois cenários, com `--eps1` e `--eps2` (4.2): `--cenario cfl` e `--cenario stocfl_cfl_tardio --split_from 20`. Os exemplos completos estão no [README do projeto](../projetos/StoCFL/README.md).

Observações de ambiente:
- `torch ≥ 2.6` usa `torch.load(weights_only=True)` por padrão. O `ParticionadorBase` passa `weights_only=False` para carregar os `ConjuntoDeDados`, o que exige `torch ≥ 1.13`. O `spacy` e o `cvxopt` já não são necessários (D-103).
- Testado com Python 3.12, torch 2.15, scikit-learn 1.9 e `fedlab==1.2.1`. O `.venv` da raiz tem tudo isso (`./setup.sh` ou `uv sync` na raiz, com as versões fixadas no `pyproject.toml`, D-132, ou `pip install -r requirements.txt`; torch 2.15.0 com CUDA, e o pipeline usa a GPU se houver). Rode com `../../.venv/bin/python` a partir de `projetos/StoCFL/`.
- O pipeline usa GPU se `torch.cuda.is_available()`, e CPU caso contrário.
- `--batch_size` e `--obbs` omitidos valem `None`, e os loaders usam o dataset inteiro como um único batch. Os outros argumentos sem default (`--n`, `--com_round`, `--num_per_round`, `--seed`) são obrigatórios na prática, e o `--cenario` é obrigatório.
- Os dados ficam em `datasets/`, na raiz do repositório (D-116; antes, `projetos/algoritmos/datasets/`), e os logs em `projetos/algoritmos/logs/`, qualquer que seja o diretório de trabalho (`CLUSTERIZACAO_FL_DADOS` e `CLUSTERIZACAO_FL_LOGS` mudam o lugar).

**Dropout com retorno (`--drop`).** Exemplo (não executado nesse tamanho; os testes abaixo usam `n` pequeno), a partir de `projetos/StoCFL/`, com 10% de chance de cair por rodada e ausências de 1 a 10 rodadas:

```bash
../../.venv/bin/python pipelines/executar_pipeline.py --cenario stocfl --n 240 --k 4 --dataset mnist --com_round 50 \
    --num_per_round 120 --train 0 --tau 0.9 --seed 0 --process 1 \
    --drop 0.1 --drop_rounds 10
```

Os testes do módulo `disponibilidade.py` (sem GPU): `../../.venv/bin/python -m unittest tests/test_disponibilidade.py -v`, a partir de `projetos/StoCFL/`. Verificação do script integrado, em 2026-11-09, com `--n 40 --k 4 --dataset mnist --com_round 6 --num_per_round 8 --train 0 --seed 0 --process 1` (a execução sem `--drop` é a referência):

| Verifica | Resultado |
|---|---|
| Regressão: sem `--drop`, igual ao código anterior | `cluster.pkl`, `psi.pkl` (31 tensores) e as linhas `client id this round` idênticos aos da execução feita antes da mudança; sem linha `unavailable` e sem `availability.pkl`. |
| Sorteio respeita a disponibilidade (`--drop 0.3 --drop_rounds 3`, também com `m = n = 40` e 12 rodadas) | Nenhum participante indisponível na mesma rodada, e nº de participantes igual a `min(m, disponíveis)` em todas as rodadas (21 a 29 com `m = 40`). Ausência consecutiva máxima: 3. |
| Invariante 5 e cobertura | Em cada rodada, todo membro de cluster com mais de um cliente já havia sido sorteado, e as chaves de `psi.pkl` eram a união dos participantes. |
| Rodada vazia (`--drop 0.99 --drop_rounds 10`, `--train 1` e `--train 0`) | Com `n = 40` e seed 0 nenhuma rodada ficou vazia, então esse caso não provou nada. Com `n = 8`, `m = 4`, 15 rodadas, as rodadas 0, 3, 4 e 6 ficaram sem participantes: o script terminou, e `cluster.pkl` e `accuracy.pkl` tiveram 15 entradas, com `{"cluster": [], "global": []}` nas rodadas vazias. |

Cuidado com `--drop` alto: com `n` pequeno e `drop` perto de 1, rodadas inteiras ficam vazias.

**Rótulos non-IID por Dirichlet (`--dirichlet_alpha`).** Passo 2 do [plano do dropout com treino](planos/plano-dropout-treino-stocfl.md) (D-045). Exemplo, a partir de `projetos/StoCFL/`:

```bash
../../.venv/bin/python pipelines/executar_pipeline.py --cenario stocfl --n 240 --k 1 --dirichlet_alpha 0.5 --dataset mnist --com_round 50 \
    --num_per_round 120 --train 1 --tau 0.8 --seed 0 --process 1
```

Os dados vão para `datasets/rotated_mnist_240_0_k1_a0.5/` (240 clientes em `train/`, o MNIST de teste inteiro em `test/data0.pkl`) e os logs para `logs/runs-rotated-mnist-n240-p120-seed0-lambda0.05-k1-a0.5-time-...`. Com `k = 1`, todo cluster é avaliado no mesmo teste, de 10 classes balanceadas, e o `accuracy.pkl` traz também o recall por classe (4.10). Testes, sem GPU (precisam do MNIST em `datasets/mnist/`): `../../.venv/bin/python -m unittest tests/test_dirichlet.py -v` (determinismo por seed, seeds e `α` diferentes dão partições diferentes, cada amostra num só cliente, mínimo de 50, `α` menor dá mais skew, o gerador global do `numpy` fica intacto, e o `evaluate_recall` dá a mesma loss e acurácia que o `evaluate` do FedLab).

Verificação, em 2026-11-10:

| Verifica | Resultado |
|---|---|
| V7: sem a flag, igual ao código anterior | `--n 40 --k 4 --com_round 4 --num_per_round 20 --train 1 --tau 0.5 --seed 0`, sem e com `--drop 0.3 --drop_rounds 3`, antes e depois da mudança: `cluster.pkl`, `psi.pkl`, `availability.pkl`, as chaves `cluster` e `global` do `accuracy.pkl` (acurácias iguais bit a bit) e as linhas do log (fora a hora e a linha de argumentos, que ganhou `dirichlet_alpha=None`) idênticos. |
| Execução com a flag | `--n 40 --k 1 --dirichlet_alpha 0.5`, 3 rodadas, `--train 1`: roda, grava as pastas com `_k1_a0.5`/`-k1-a0.5`, e em todos os clusters a acurácia é igual a `Σ_c recall_c · fração_c` no teste (até 1e-9). |
| V8: as 20 partições de `n = 240` (seeds 0 a 9, `α` = 0.5 e 1.0) | Todas geradas, ~3 s cada, 60.000 amostras sem repetição. `α = 0.5`: mínimo de 51 a 74 amostras por cliente, máximo de 448 a 709, mediana de 253 a 258, maior classe com 41–44% das amostras do cliente (média). `α = 1.0`: mínimo de 71 a 121, máximo de 379 a 608, mediana de 254 a 259, maior classe com 32–33%. Duas delas (`α = 0.5` seed 0 e `α = 1.0` seed 7), geradas de novo noutra pasta, deram arquivos idênticos (pixels e rótulos). Ocupam 228 MB cada (4,5 GB as 20). |

**Escolha de `τ` para o Dirichlet por Monte Carlo (`notebooks/varredura-tau-dirichlet.ipynb`).** Passo 3 do [plano do dropout com treino](planos/plano-dropout-treino-stocfl.md) (D-046). O notebook [notebooks/varredura-tau-dirichlet.ipynb](../projetos/algoritmos/notebooks/varredura-tau-dirichlet.ipynb) sorteia 400 valores de `τ ~ U[0.3, 1.0]` e, para cada um, roda a clusterização (`--train 0`) nas 120 combinações da grade (`α` = 0.5 e 1.0, seeds 0 a 9, `m` = 100% e 50%, `d` = 0, 0.05 e 0.1, `--drop_rounds 10`, 50 rodadas, `n = 240`). O `τ` da grade é o de **maior ARI médio contra um gabarito**: o agrupamento hierárquico (Ward, euclidiano) das proporções de classes dos clientes, com `k` de 2 a 40 escolhido pela maior silhueta. As 48.000 simulações não usam o script, e sim um **simulador da fusão**: com `--train 0`, a partição só depende dos `Ψ` e do sorteio, e o cosseno entre centros de clusters sai da matriz de Gram `G = ΨΨᵀ` (`S_AB/√(S_AA·S_BB)`, com `S` a soma dos blocos). Os `Ψ` vêm do script real (uma execução de 1 rodada com `m = 100%` por `α` e seed), e o sorteio repete o do script (`random.seed(seed)` e `Availability`). Execução de 2026-11-10: 20 execuções de `Ψ` (~45–60 s cada), Monte Carlo em 43 s (20 processos na CPU), 9 execuções de validação (95–332 s), ~42 min no total.

| Verifica | Resultado |
|---|---|
| Cossenos da rodada 0 (saída padrão, 6 casas) contra `G` | Diferença máxima de 2,4e-5 a 2,9e-5. **Não é só arredondamento:** o `Ψ` sai normalizado em float32 na GPU (norma 1 + ~1e-5) e o script calcula o cosseno em float32 na CPU (`cosine_sim`), com erro dessa ordem; o simulador usa o valor exato em float64. Uma fusão só divergiria se um cosseno ficasse a menos de ~3e-5 de `τ`. |
| Simulador × script, 9 execuções reais de 50 rodadas (`α` = 0.5 e 1.0; `m` = 50% com `d = 0.1` e `m` = 100% com `d = 0.05`; `τ` = 0.75, 0.85 e o escolhido) | Sorteados, indisponíveis, partição e pares de clusters comparados **iguais em todas as rodadas das 9**; cossenos a até 2,9e-5. |
| Modo `DADOS_JSON` (política 7) | As mesmas 2 figuras e 7 tabelas que o modo com logs, comparadas campo a campo, sem alterar o JSON; depois de apagados os logs, o modo com logs para com `RuntimeError` e o modo JSON replota em 3 s. Essa checagem achou um erro: o `df.to_json` do pandas grava só 10 algarismos, e a conferência que refaz linhas do Monte Carlo pelo simulador falhava; o notebook passou a gravar em precisão completa. |

Etapa A do plano (partição depois da rodada 0 com `m = 100%`, o grafo "cosseno > `τ`" entre clientes; média nas 10 seeds), que confirma a medição da seção 4.3 do plano com o script real:

| `τ` | `α = 0.5`: clusters / maior / singletons | `α = 1.0`: clusters / maior / singletons |
|---|---|---|
| 0.70 | 2,7 / 238 / 1,7 | 2,5 / 238 / 1,3 |
| 0.75 | 10,0 / 230 / 8,3 | 13,6 / 225 / 10,8 |
| 0.80 | 30,6 / 192 / 25,4 | 53,5 / 132 / 40,3 |
| 0.85 | 79,8 / 39 / 62,0 | 127,0 / 34 / 99,6 |
| 0.90 | 142,3 / 17 / 117,2 | 197,1 / 12 / 177,1 |

Resultado do Monte Carlo (médias nas 120 combinações para o `τ` sorteado mais próximo de cada valor):

| `τ` | ARI | clusters | maior | singletons | TVD cliente–cluster |
|---|---|---|---|---|---|
| 0.70 | 0,024 | 18,2 | 173,9 | 9,6 | 0,397 |
| 0.75 | 0,081 | 32,0 | 141,4 | 19,6 | 0,357 |
| 0.80 | 0,194 | 61,2 | 88,9 | 42,2 | 0,275 |
| **0.84683** (escolhido) | **0,305** | 109,5 | 28,6 | 82,3 | 0,154 |
| 0.90 | 0,180 | 172,8 | 12,6 | 149,1 | 0,064 |
| 0.95 | 0,034 | 221,2 | 5,1 | 210,6 | 0,014 |

- **`τ = 0.84683`** (o sorteado era 0,8468334; o arredondamento para 3 casas mudava o ARI médio e foi descartado). 12 dos 400 `τ` ficam a até 0,01 do ARI máximo, de 0,837 a 0,859. Cada `α` sozinho escolheria 0,851 (`α = 0.5`, ARI 0,381) e 0,841 (`α = 1.0`, ARI 0,238).
- Em `τ = 0.84683`: `α = 0.5` dá 75 a 98 clusters em média por cenário, com 58 a 71 singletons e ARI 0,37–0,39; `α = 1.0` dá 120 a 138 clusters, com 93 a 103 singletons e ARI 0,23–0,24. Com `m = 100%` há menos clusters que com `m = 50%` (75 contra 98 com `α = 0.5`), porque todo cluster é comparado com todos em toda rodada. O dropout muda pouco: com `m = 100%` aumenta o nº de clusters (74,7 → 80,9 → 84,3 com `α = 0.5`) e diminui o maior cluster (46,9 → 41,4 → 35,3); com `m = 50%` quase não muda. A cobertura é 1,0 em todas.
- **O gabarito é fraco.** A silhueta é baixa (0,20–0,26 com `α = 0.5` e 0,15–0,17 com `α = 1.0`): as proporções de classes do Dirichlet não formam grupos nítidos. O `k` escolhido é 10 em 7 das 10 seeds de `α = 0.5` (34 e 39 nas outras) e varia de 2 a 40 com `α = 1.0`, **batendo no limite de 40 em 5 seeds**. O ARI máximo é baixo (0,30), e o `τ` escolhido depende desse gabarito.
- **Regime do `τ` escolhido:** muitos clusters pequenos (~110 de 240 clientes, ~82 singletons, maior cluster ~29), perto do extremo "cada cliente é um cluster" (Ditto, 4.9). O plano (seção 11) avisa que a acurácia por cluster tem viés de composição nesse caso.
- **Sensibilidade ao gabarito (seção 7 do notebook, D-050).** O Monte Carlo foi refeito, com os mesmos 400 `τ` e as 120 combinações, contra outros três gabaritos: Ward com `k` até 80, ligação média com distância de cosseno (`k` até 40) e Ward com `k` fixo em 10. A simulação partiu só dos dados do JSON (51 s na CPU, sem rodar o script) e refez as 48.000 linhas do Monte Carlo com o mesmo ARI da escolha.

| Gabarito | `τ` de maior ARI | ARI máx | `τ` a até 0,01 do máx | ARI em `τ = 0.84683` | `k` médio (`α` = 0.5 / 1.0) | silhueta (`α` = 0.5 / 1.0) |
|---|---|---|---|---|---|---|
| Ward, `k` ≤ 40 (o da escolha) | 0.847 | 0,305 | 0.837–0.859 | 0,305 | 15 / 30 | 0,23 / 0,17 |
| Ward, `k` ≤ 80 | 0.871 | 0,308 | 0.851–0.878 | 0,294 | 39 / 76 | 0,23 / 0,18 |
| Média, cosseno, `k` ≤ 40 | 0.841 | 0,396 | 0.836–0.850 | 0,394 | 12 / 29 | 0,39 / 0,28 |
| Ward, `k = 10` | 0.830 | 0,298 | 0.827–0.843 | 0,287 | 10 / 10 | 0,23 / 0,16 |

  **Leitura:** o `τ` de maior ARI fica entre 0,830 e 0,871 nos quatro gabaritos, e em `τ = 0.84683` o ARI fica a no máximo 0,014 do melhor de cada um, então a escolha **não depende muito do gabarito**. O que muda é o `k`: com o limite em 80, o `k` de `α = 1.0` vai a 68–80 (e bate em 80 em 2 seeds), porque a silhueta continua subindo devagar com `k`. Isso confirma que as proporções de classes não têm grupos nítidos; o gabarito é uma régua de granularidade, não uma verdade.
- **Segundo `τ` da grade: 0.8** (D-050), para a conclusão sobre o dropout não depender de um `τ` só. No Monte Carlo, `τ = 0.8` dá ARI 0,194 e, em média, 61 clusters, o maior com 89 clientes e 42 singletons. **A média esconde dois regimes:** com `m = 50%` são 62 a 85 clusters, o maior com 31 a 39 clientes; com `m = 100%`, um **cluster gigante** (192 clientes com `α = 0.5` e 132 com `α = 1.0`, sem dropout) mais singletons, e é aí que o dropout mais muda a partição (o gigante encolhe para 152 e 105 com `d = 0.1`, e o nº de clusters sobe de 30 para 45 e de 52 para 66). Com `m = 100%`, todo cluster é comparado com todos em toda rodada, e o *single linkage* encadeia mais. A tabela completa está na seção 7 do notebook.
- Os logs (29 pastas e 29 saídas, 42 GB) foram apagados depois da verificação (D-046). Os dados estão em `logs/resultados-varredura-tau-dirichlet.json` (25 MB; cópia em `docs/resultados/resultados-varredura-tau-dirichlet.json.gz`): `G` de cada `(α, seed)`, histogramas, gabarito, sorteios, as 48.000 linhas do Monte Carlo e a validação. Com `G` e os sorteios, o simulador refaz qualquer simulação sem rodar o script.

**Notebook do dropout com treino (`notebooks/dropout/treino.ipynb`).** Passo 4 do [plano](planos/plano-dropout-treino-stocfl.md) (D-047). O [notebooks/dropout/treino.ipynb](../projetos/algoritmos/notebooks/dropout/treino.ipynb) roda `StoCFL-FCC+CFL.py --train 1 --k 1 --dirichlet_alpha α` por `subprocess` na grade do plano: `τ` = 0.84683 e 0.8 (D-050), `α` = 0.5 e 1.0, `m` = 100% e 50%, sem dropout e `d` = 0.05 e 0.1 (`--drop_rounds 10`), seeds 0 a 9, 50 rodadas, `n = 240`, `lr = 0.1`, 5 épocas, `μ = 0.05`, batch cheio (240 execuções, as 120 do primeiro `τ` primeiro; `TAUS = [0.84683]` roda só elas). Por execução, lê a partição, os sorteados, os indisponíveis, a acurácia e o recall de cada cluster avaliado (`accuracy.pkl`, com os ids das linhas `Round r, Cluster c` do log) e os cossenos da última rodada, e confere V3 (acurácia do log = `accuracy.pkl`, mesmos clusters), V4 (50 entradas) e a saída padrão; antes de apagar o `psi.pkl` (`APAGAR_PSI = True`), confere que as chaves dele são os clientes sorteados (I5). Métricas: acurácia do modelo do cluster e do global, ponderadas pelos participantes de cada cluster avaliado, no teste balanceado e **ponderadas pela distribuição de rótulos do cluster** (`Σ_c p_c · recall_c`), o valor final (média das últimas `JANELA_FINAL = 10` rodadas), o ganho, a rodada em que a acurácia do cluster passa de `LIMIAR_ACC = 0.90` (no teste balanceado e na ponderada), as mesmas acurácias **separadas entre clusters de um cliente e clusters de 2 ou mais** (`*_uni`, `*_multi`, com a fração de participantes em singletons, `part_uni`; D-051), o nº de clusters, o maior, os singletons, a TVD e a rodada estável; dropout − sem dropout por seed com Wilcoxon. Gráficos em Plotly: curvas por rodada (por `τ` e `α`, uma coluna por `m`), caixas por seed e heatmaps cluster × classe dos 20 maiores clusters da partição final. A conferência da cobertura contra o `psi.pkl` é herdada do JSON anterior quando o notebook é executado de novo depois de o `psi.pkl` ter sido apagado. A última célula grava `logs/resultados-dropout-treino.json.gz` (o JSON compactado com gzip; **não é versionado**, D-053) com os dados brutos (política 7), e com `DADOS_JSON = True` o notebook só lê o JSON. A grade foi executada em 2026-11-10 a 12 (resultados abaixo, D-052).

Smoke test do notebook, em 2026-11-10 (passo 5; D-048), com uma cópia reduzida: `n = 48`, 6 rodadas, seeds 0 e 1, os demais parâmetros iguais (24 execuções):

| Verifica | Resultado |
|---|---|
| As 17 células rodam | Sem erro, com 8 figuras Plotly (2 de curvas, 2 de caixas e 4 heatmaps) e as 2 tabelas. Uma segunda execução reaproveitou as 24 (7 s). |
| V1: o treino não muda o sorteio nem a partição | 4 execuções `--train 0` com os mesmos parâmetros (`α` = 0.5 e 1.0; `m` = 100% e 50%; com e sem dropout): `cluster.pkl`, sorteados e `availability.pkl` idênticos aos da execução `--train 1`. |
| V2/I5, V3, V4 e saída padrão | Conferidas nas 24 execuções: cobertura do log = chaves do `psi.pkl`; acurácias do log = `accuracy.pkl`; 6 entradas por rodada; linhas `Global acc` da saída padrão = log. |
| V6: modo `DADOS_JSON` | As mesmas 8 figuras e 2 tabelas, campo a campo, sem alterar o JSON. Com os logs apagados, o modo com logs para com `RuntimeError`. |
| Tempo | 24 execuções em 24 min (43–87 s cada, com a geração dos dados). Por rodada, a avaliação custa ~0,22 s por cluster avaliado (dois `evaluate_recall` no teste de 10.000 imagens, que o script **relia do disco** a cada avaliação; corrigido depois pelo cache de lotes, abaixo) e o treino ~0,09 s por cliente sorteado. |

Segundo smoke test, em 2026-11-10, com os dois `τ` e a separação entre singletons e clusters de 2+ (D-051), na mesma cópia reduzida (48 execuções, 12,5 min, com o cache de lotes): as 17 células rodam sem erro, com 16 figuras e 3 tabelas; a segunda execução reaproveitou as 48 (7 s); o modo `DADOS_JSON` deu as mesmas saídas sem alterar o JSON; a trava parou sem os logs. Ele achou um erro: na segunda execução o `psi.pkl` já tinha sido apagado, e a conferência da cobertura ia para o JSON como `None`; agora vem do JSON anterior, e ficou `True` nas 48 nas duas execuções. A acurácia do modelo global é **igual nos dois `τ`**, como esperado: o `gmodel` não depende da clusterização, e o sorteio não depende de `τ`. Os artefatos (~0,9 GB) foram apagados.

**Estimativa da grade completa:** a primeira, de ~65 h para as 120 execuções, foi uma extrapolação deste smoke test e **estava alta**: os clientes de `n = 240` têm um quinto das amostras dos de `n = 48`, e o treino custa menos. As medições em `n = 240` e a estimativa atual estão logo abaixo (cache de lotes). Os números do smoke test (`n = 48`, 6 rodadas) não dizem nada sobre o efeito do dropout. Os artefatos do smoke test (logs, o JSON e os dados de `n = 48`, ~0,9 GB) foram apagados.

**Cache de lotes no `RotatedMNISTTrainer`, em 2026-11-10** (D-049; 4.6). Verificação e medição com `n = 240`, `--dirichlet_alpha 0.5`, seed 0, `τ = 0.84683`, `--train 1`, na GPU, uma execução por vez:

| Verifica | Resultado |
|---|---|
| Regressão no caminho Dirichlet (6 rodadas; `m` = 100% sem dropout e `m` = 50% com `d = 0.1`), antes e depois do cache | `cluster.pkl`, `psi.pkl`, `availability.pkl`, o `accuracy.pkl` inteiro (acurácias e recalls de 451 e 318 avaliações), o log, o `cos_rec.log` e o `cluster_rec.log` idênticos. |
| Regressão no caminho de rotação (`n = 40`, `k = 4`, 4 rodadas, `--train 1`, sem e com `--drop 0.3 --drop_rounds 3`) | Os mesmos arquivos idênticos aos do código anterior. |
| Tempo por rodada (rodadas 1 em diante), antes → depois | `m` = 100%: 26,7 s → 8,3 s. A avaliação caiu de 17,6 s para 1,7 s (75 clusters avaliados: de 0,235 s para 0,023 s por cluster), e o resto (clusterização e treino) de 9,0 s para 6,6 s. `m` = 50% com `d = 0.1`: 17,9 s → 5,8 s. Rodada 0 com `m` = 100% (observa os 240 clientes e calcula 28.680 cossenos): 82 s → 49 s. |
| Execuções completas de 50 rodadas, com o cache | `m` = 100% sem dropout: 469 s (7,8 min). `m` = 50% com `d = 0.1`: 257 s (4,3 min). Sem o cache seriam ~23 min e ~15 min (extrapolado das 6 rodadas medidas). |
| `α = 1.0`, `τ = 0.84683` (6 rodadas, com o cache; 114 e 87 clusters avaliados por rodada) | 12,4 s por rodada com `m` = 100% e 8,1 s com `m` = 50%, ou ~11 min e ~7 min por execução de 50 rodadas (extrapolado). |

**Estimativa da grade de 120 execuções com `τ = 0.84683`, com o cache: ~15 h** (mais ~9 h para as 120 de `τ = 0.8`, medidas em 6 rodadas: 6,2 a 7,0 s por rodada com `m` = 100% e 4,7 a 5,8 s com `m` = 50%; ~24 h a grade de 240) (`α = 0.5`: 30 execuções de ~7,8 min e 30 de ~4,3 min; `α = 1.0`: 30 de ~11 min e 30 de ~7 min), contra ~45 h sem o cache (as de `α = 1.0` sem o cache não foram medidas: 0,235 s por cluster avaliado mais o resto da rodada). Medido só na seed 0, e os cenários com dropout de `m` = 100% têm menos participantes e devem custar menos. O que sobra por rodada é a clusterização (os centros e os cossenos entre os 75 a 115 clusters sorteados, na CPU), os dois treinos por cliente e a regravação do `psi.pkl` de 1,5 GB. As pastas de logs das medições (~18 GB, fora do repositório) foram apagadas.

**Execução da grade completa com treino, de 2026-11-10 a 2026-11-12** (D-052, D-055). As 240 execuções (`τ` = 0.84683 e 0.8 × `α` = 0.5 e 1.0 × `m` = 100% e 50% × sem dropout e `d` = 0.05 e 0.1 × seeds 0 a 9, 50 rodadas, `n = 240`) somaram 22,5 h de execução do script (de 3,5 a 12,5 min cada). A máquina **caiu duas vezes** sem desligamento registrado (às 23:05 de 11-10, depois de 40 execuções, e às 08:41 de 11-12, depois de 232); nas duas, as execuções concluídas estavam íntegras, a interrompida foi apagada, e o notebook retomou reaproveitando as concluídas. Médias nas 10 seeds; acurácias finais = média das rodadas 41 a 50; "ponderada" = pela distribuição de rótulos do cluster (D-047); Wilcoxon por seed, dropout − sem dropout, sem correção para comparações múltiplas.

| `τ` | `α` | `m` | acc cluster (teste balanceado): sem / `d = 0.05` / `d = 0.1` | acc ponderada do cluster: sem / 0.05 / 0.1 | acc global | ganho ponderado sobre o global (sem dropout) | clusters finais: sem / 0.05 / 0.1 | maior cluster (sem dropout) |
|---|---|---|---|---|---|---|---|---|
| 0.84683 | 0.5 | 100% | 0,763 / 0,747 / 0,734 | 0,912 / 0,912 / 0,910 | 0,895–0,896 | +0,016 (10 de 10 seeds) | 75 / 81 / 84 | 47 |
| 0.84683 | 0.5 | 50% | 0,704 / 0,702 / 0,705 | 0,911 / 0,910 / 0,909 | 0,895 | +0,014 (10 de 10) | 98 / 97 / 97 | 22 |
| 0.84683 | 1.0 | 100% | 0,773 / 0,765 / 0,756 | 0,904 / 0,902 / 0,899 | 0,899 | +0,005 (10 de 10) | 120 / 124 / 126 | 35 |
| 0.84683 | 1.0 | 50% | 0,737 / 0,736 / 0,736 | 0,898 / 0,897 / 0,897 | 0,899 | −0,002 (1 de 10) | 137 / 137 / 138 | 20 |
| 0.8 | 0.5 | 100% | 0,854 / 0,836 / 0,817 | 0,898 / 0,899 / 0,899 | 0,895–0,896 | +0,002 (7 de 10) | 31 / 40 / 45 | 192 |
| 0.8 | 0.5 | 50% | 0,759 / 0,759 / 0,759 | 0,910 / 0,909 / 0,908 | 0,895 | +0,013 (10 de 10) | 62 / 62 / 62 | 36 |
| 0.8 | 1.0 | 100% | 0,847 / 0,834 / 0,822 | 0,900 / 0,899 / 0,898 | 0,899 | +0,001 (5 de 10) | 52 / 60 / 66 | 132 |
| 0.8 | 1.0 | 50% | 0,782 / 0,781 / 0,781 | 0,901 / 0,900 / 0,900 | 0,899 | +0,002 (10 de 10) | 84 / 84 / 86 | 31 |

- **O dropout não muda o modelo global** (diferença de no máximo 0,0004 em todos os casos) e **quase não muda a acurácia ponderada dos modelos de cluster**: de −0,0048 (`τ = 0.84683`, `α = 1.0`, `m = 100%`, `d = 0.1`) a +0,0017 (`τ = 0.8`, `α = 0.5`, `m = 100%`) no ganho ponderado, menos de meio ponto. Várias dessas diferenças são consistentes entre as seeds (`p = 0,002` com `m = 100%`), mas pequenas.
- **No teste balanceado, a acurácia do cluster cai com dropout só com `m = 100%`**: −1,6 e −3,0 pontos (`τ = 0.84683`, `α = 0.5`, `d` = 0.05 e 0.1), −0,9 e −1,7 (`α = 1.0`), −1,8 e −3,7 e −1,4 e −2,5 com `τ = 0.8`, todas com `p = 0,002`; com `m = 50%`, no máximo 0,2 ponto e sem significância. **É sobretudo efeito de composição:** com `m = 100%` o dropout deixa mais clusters e menores (+3 a +14 clusters no fim, maior cluster de 192 para 152 com `τ = 0.8` e `α = 0.5`), e um modelo mais especializado mede pior no teste balanceado, sem perder na distribuição do próprio cluster (a ponderada quase não muda).
- **O dropout atrasa:** a acurácia ponderada passa de 0,90 de 1,8 a 7,1 rodadas mais tarde com `τ = 0.84683` e `m = 100%` (`p` ≤ 0,012), e a partição estabiliza 8 a 14 rodadas mais tarde (`p = 0,002`); com `m = 50%` o atraso no limiar é de 0,2 a 3,7 rodadas, quase sempre sem significância, e o da partição de 3 a 12. É o mesmo efeito do teste sem treino (D-037): o dropout só adia a observação dos clientes.
- **Onde a clusterização ajuda:** com `α = 0.5`, os modelos de cluster ficam 1,3 a 1,6 ponto acima do global na acurácia ponderada, em todas as seeds, nos dois `τ` (exceto `τ = 0.8` com `m = 100%`, em que o cluster gigante é quase o global: +0,2). Com `α = 1.0` o ganho fica entre −0,3 e +0,5 ponto. Separando os clusters avaliados: os de **2 ou mais clientes** ganham +1,9 a +2,1 pontos com `α = 0.5` e +1,0 a +1,3 com `α = 1.0` (`τ = 0.84683`); os **singletons** ficam iguais ou abaixo do global (até −2,3 pontos com `α = 1.0` e `m = 50%`) e são 24% a 45% dos participantes. Ou seja, o ganho vem dos clusters de mais de um cliente, e os modelos de um cliente só (perto do Ditto, 4.9) não ajudam.
- **O limiar de 0,90 na acurácia ponderada** não é atingido em todas as seeds: com `τ = 0.8` e `m = 100%`, falta em 2 a 5 seeds de `α = 0.5` e em 3 de `α = 1.0`; com `τ = 0.84683`, em 2 a 4 seeds de `α = 1.0`, `m = 50%`.
- **Verificações (política 7):** V3, V4 e a saída padrão conferidas nas 240 execuções; o modo `DADOS_JSON` deu as mesmas 16 figuras e 3 tabelas que o modo com logs, sem alterar o JSON; com os logs apagados, a trava para. A conferência da cobertura contra o `psi.pkl` (I5) foi feita durante a execução em todas, mas o resultado de 232 se perdeu nas duas quedas, antes de o JSON ser gravado (só 8 têm `cobertura_igual_psi = True`; as outras, `None`). No lugar dela, o simulador da fusão (`notebooks/varredura-tau-dirichlet.ipynb`), com a matriz de cossenos daquele JSON, refez as 240 execuções: os sorteados e os indisponíveis coincidiram nas 240, e a partição de todas as rodadas em **238 de 240**. Nas 2 restantes (`τ = 0.84683`; `α = 1.0`, `m = 100%`, `d = 0.05`, seed 1, a partir da rodada 6; e `α = 0.5`, `m = 50%`, `d = 0.1`, seed 5, a partir da rodada 2), um par de clusters tinha cosseno a 5e-6 e 1,1e-5 de `τ`: o script, em float32, viu 0,846846 e 0,846837 (acima de `τ`, e fundiu), e o simulador, em float64, 0,8468249 e 0,8468192. É o caso previsto na D-046, e muda o cluster de 8 a 12 clientes nessas 2 execuções do Monte Carlo, não da grade, que usa o script.
- **Resultados guardados** em `logs/resultados-dropout-treino.json.gz` (45,6 MB; 504 MB descompactado), **fora do repositório** (D-053, D-054). Os logs da grade (240 pastas e 240 saídas padrão, 1,7 GB; o `psi.pkl` de cada execução já tinha sido apagado no fim dela) foram apagados. A cópia executada do notebook foi apagada (D-068); `DADOS_JSON = True` replota as figuras.

**Relatório das duas grades do dropout:** [relatorio-dropout.md](estudos/relatorio-dropout.md) (D-056) compara esta grade com a do `notebooks/dropout/clusterizacao.ipynb` (abaixo). Ele traz dois fatos medidos nos JSONs, sem rodar nada: (1) para cada seed, `m` e `d`, os sorteados e os indisponíveis são **idênticos em todas as rodadas** nas duas grades (480 pares conferidos), porque o sorteio não depende dos dados, de `τ` nem do treino; (2) nesta grade, ao contrário da outra, a rodada estável **não** coincide com a 1ª rodada de cobertura total: fica de 9 rodadas antes a 33 depois dela, porque os últimos clientes observados ficam singletons e porque clusters já observados ainda se fundem quando são sorteados juntos.

**Notebook do dropout.** O [notebooks/dropout/clusterizacao.ipynb](../projetos/algoritmos/notebooks/dropout/clusterizacao.ipynb) (passo 4 do [plano](planos/plano-dropout-stocfl.md); D-035) roda `StoCFL-FCC+CFL.py --train 0` por `subprocess` em Rotated MNIST com `n = 240`, 50 rodadas, `τ = 0.75` e 10 seeds (0 a 9), **sem dropout** e com `--drop` = 0.05 e 0.1 (`--drop_rounds 10`), para `m` = 100% e 50% e `k` = 8 e 16: 120 execuções, ~190 GB de `psi.pkl` e ~54 GB de dados (`APAGAR_PSI = True` apaga o `psi.pkl` de cada execução concluída). Lê o `cluster.pkl`, o `availability.pkl` e o log, e mostra em Plotly: nº de clusters, ARI, cobertura e participantes por rodada (média e faixa mín–máx entre as seeds), o resultado final por seed, **matrizes de confusão** (grupo real × grupo previsto somada nas seeds, e cluster × grupo real por seed) e a diferença dropout − sem dropout por seed com o teste de Wilcoxon. Reaproveita execuções concluídas só se o `τ`, o `k`, o `m`, a seed e o `drop` registrados na linha de argumentos do log baterem (o nome da pasta não traz o `τ`). A última célula grava `logs/resultados-dropout.json` (~13 MB; o git ignora `logs/`, e a cópia versionada é a compactada em `docs/resultados/resultados-dropout.json.gz`, D-041) com os parâmetros, uma entrada por execução (métricas finais, a partição final e os dados brutos `rotulos_por_rodada`, `sorteados_por_rodada`, `indisponiveis_por_rodada` e `cossenos_entre_clusters`), as métricas de cada rodada, as duas tabelas de resumo e as matrizes de confusão somadas nas seeds. Com `DADOS_JSON = True` (célula 1), o notebook lê esse arquivo no lugar dos logs e só plota; sem as execuções e com o JSON desta grade já gravado, ele para com um aviso em vez de rodar tudo de novo (`REEXECUTAR = True` força a nova execução) (D-039).

Verificação do notebook, em 2026-11-09, com uma cópia reduzida (`n = 48`, 6 rodadas, seeds 0 e 1, os demais parâmetros iguais; 24 execuções):

| Verifica | Resultado |
|---|---|
| As 15 células rodam | Sem erro, com 12 figuras Plotly (2 por `k` por rodada, 2 de caixas e 8 de matrizes de confusão). Uma segunda execução, com as 24 execuções já prontas, reaproveitou todas. |
| I5 do plano: o notebook lê as execuções novas | A cobertura calculada a partir do log foi igual às chaves de `psi.pkl` nas 24 execuções. |
| Participantes com dropout | Com `m = 100%`, 41,3 (`d = 0.05`) e 37,8 (`d = 0.1`) de 48 em média, coerente com a disponibilidade medida (0,86 e 0,79 nas 6 rodadas); com `m = 50%`, 24, igual ao sem dropout. |
| Reaproveitamento de logs antigos | Com `τ = 0.75`, só duas execuções antigas de `n = 240` valem (seed 0, `m = 100%`, `k` = 8 e 16, sem dropout, da busca de `τ` do notebook de `m`); com `τ = 0.9` valem as do notebook de `m`. Logs anteriores à flag `--drop` valem como `drop = 0`. |
| Célula do JSON | Testada fora do notebook sobre 3 execuções reais de `n = 240` (seed 0, `k = 8`, `m = 100%`, os 3 cenários): JSON estrito (sem `NaN`), nº de clusters de cada partição igual ao da execução e 50 linhas por rodada e por execução. |

**Execução da grade completa, em 2026-11-09** (D-037). São 120 execuções: 118 novas, em 205 min na GPU, e 2 reaproveitadas da busca de `τ` de 2026-11-06 (seed 0, `m` = 100%, sem dropout, `k` = 8 e 16). O notebook rodou sem erro e gravou `logs/resultados-dropout.json` (o git ignora `logs/`; a cópia versionada é `docs/resultados/resultados-dropout.json.gz`, D-041; conferido: JSON estrito, 120 execuções, 6000 linhas por rodada, última rodada igual às métricas finais). Em 2026-11-10, a pedido do usuário, as 118 pastas de logs novas (~180 GB, a maior parte `psi.pkl`) e os 118 arquivos `pipeline-dropout-*.txt` foram **apagados**, depois de o JSON passar a guardar os dados brutos (D-039); as 2 execuções de 06/11 e as pastas dos outros notebooks foram apagadas depois (D-040). O `pipeline-dropout-*.txt` apagado guardava também a lista de cossenos de **cada rodada**, que não foi salva: no JSON só há a da última rodada (`cossenos_entre_clusters`). O campo `pasta` do JSON é só histórico. A cópia do notebook com as saídas, gerada no modo `DADOS_JSON` (D-038), foi apagada (D-068); `DADOS_JSON = True` replota os gráficos.

| Resultado | Valor |
|---|---|
| Partição final | ARI = 1,0 e nº de clusters = `k` nas 120 execuções, com e sem dropout, inclusive `k = 16` com `τ = 0.75` (`seeds_colapso` = 0 em todos os cenários). Nenhum par misturado ou separado e nenhum cliente fora da diagonal nas 12 matrizes de confusão somadas. Cobertura final de 1,0 em todas. |
| Rodada estável (média; mín–máx entre as seeds) | `m` = 100%: 1 sem dropout, 10,7 (10–11) com `d = 0.05` e 10,9 (10–11) com `d = 0.1`. `m` = 50%: 10,4 (6–19), 14,1 (12–20) e 14,6 (13–20). Os valores são os mesmos para `k` = 8 e 16. |
| Dropout − sem dropout (Wilcoxon por seed, sem correção para comparações múltiplas) | ARI final: Δ = 0, `p` = 1 nos 8 casos. Rodada estável: `m` = 100%, +9,7 e +9,9 rodadas (`p` = 0,002 nas duas); `m` = 50%, +3,7 (`p` = 0,098) e +4,2 (`p` = 0,027). |
| Participantes por rodada (média) | `m` = 100%: 240 sem dropout, 189,4 (`d = 0.05`) e 156,8 (`d = 0.1`). `m` = 50%: 120 nos três, porque sempre havia ao menos 120 clientes disponíveis. |
| Disponibilidade média medida | 0,789 (`d = 0.05`) e 0,653 (`d = 0.1`), dentro de 0,01 da fórmula `1/(1 + d·(L_max+1)/2)` (0,784 e 0,645). |
| Folga até a fusão de clusters já formados (`τ` menos o maior cosseno entre os clusters da partição final, do `cos_rec.log`) | `k = 8`: 0,380 em média (0,364–0,407). `k = 16`: 0,027 (0,019–0,036), isto é, o maior cosseno entre clusters distintos fica em 0,714–0,731 contra `τ = 0.75`. É a mesma em todos os cenários de `m` e de dropout (depende só de `k` e da seed), coerente com a partição final ser a mesma. **Não é a margem até o colapso**: a borda inferior real de `τ` vem dos cossenos entre clientes na rodada 0 e é maior (para `k = 16` e seed 0, 0,7397; margem real em `τ = 0.75` de só 0,010; ver o [relatório](estudos/relatorio-m-k-tau.md)). Só a seed 0 tem essa matriz guardada (D-040). |

**Replot sem os logs (verificado antes de apagar).** O notebook em modo `DADOS_JSON`, sem ler logs, gerou as mesmas 12 figuras (dados e layout, comparados campo a campo) e as mesmas 2 tabelas que o modo com logs, e não alterou o JSON. Com os logs já apagados, ele recusa rodar a grade (erro `RuntimeError` com a instrução) e o modo `DADOS_JSON` plota em ~6 s. Na checagem, a chave nova `participantes` (os sorteados) colidia com a métrica `participantes` (a média por rodada) e foi renomeada para `sorteados_por_rodada`.

Nas 120 execuções, a rodada estável é exatamente a primeira rodada com cobertura de 100%, e o ARI chega a 1,0 nessa mesma rodada, nunca antes. Por isso `k` = 8 e `k` = 16 têm a mesma rodada estável em todas as execuções: com `--train 0` a partição só depende de quais clientes já foram observados (`Ψ` é fixo, seção 4.5), e o efeito do dropout é só **atrasar** a rodada em que o último cliente aparece.

**Limites:** como o ARI final é 1,0 em todas as execuções, a grade só distingue os cenários pela rodada estável e pelos participantes. Ela **não mostra se o dropout piora a partição final**, porque em 50 rodadas todo cliente foi observado em todos os cenários. Para isso, seria preciso um cenário em que a cobertura não chegue a 100% (menos rodadas, `m` menor, `d` ou `L` maiores). O `τ = 0.75` ficou na borda inferior da janela de `k = 16` ([relatório de m, k e τ](estudos/relatorio-m-k-tau.md)) e não colapsou em nenhuma das 10 seeds, mas com margem real de só 0,010 para a seed 0 (borda inferior em 0,7397; as outras seeds não têm a matriz de cossenos guardada), e isso vale só para `n = 240`, `m` = 100% e 50%. Os gráficos foram conferidos só pela estrutura (nº de figuras e de traços), **não visualmente**: não há `kaleido` nem outra forma de renderizar imagem no ambiente. A comparação com a grade com treino está no [relatório do dropout](estudos/relatorio-dropout.md).

**Teste da fração de clientes por rodada (`m`).** O notebook [notebooks/fracao-clientes.ipynb](../projetos/algoritmos/notebooks/fracao-clientes.ipynb) roda `StoCFL-FCC+CFL.py --train 0` por `subprocess` em Rotated MNIST (`n = 200`, `k = 4`, `τ = 0.5`, 50 rodadas, seed 0) com `m` = 100%, 50%, 25% e 10%, e mede nº de clusters, ARI, pureza e cobertura por rodada a partir do `cluster.pkl` e do log. Execução de 2026-11-05 com `τ = 0.5` (1 seed, 1 execução por `m`, GPU), em ~5 min no total. Depois dela, o notebook passou a vir com `τ = 0.9` e `m` = 5% a mais na lista (D-024), e depois com `n = 240` e a lista `KS = [4, 8, 16]` de grupos reais (D-029; o `k = 4` de `n = 240` não reaproveita a partição de `n = 200`); os resultados dessa configuração (execução de 2026-11-06, 15 execuções do teste de `m` e a busca de `τ` por `k`) estão analisados no [relatório de m, k e τ](estudos/relatorio-m-k-tau.md). As pastas de logs dessas execuções (153, ~222 GB) foram **apagadas em 2026-11-10** e o que importa está em `logs/resultados-fracao-clientes.json` (~23 MB; cópia versionada compactada em `docs/resultados/resultados-fracao-clientes.json.gz`; D-040, D-041): por execução, os parâmetros, as métricas finais e por rodada, o cluster de cada cliente e os clientes sorteados em cada rodada, os cossenos entre clusters da última rodada e o maior cosseno de cada rodada, mais a matriz de cossenos entre clientes da rodada 0 para cada `n` e `k` (`cossenos_clientes_rodada_0`). O notebook ainda **não lê** esse JSON: executar as células de execução do notebook roda tudo de novo. Desde o commit `4c153d5` (2026-11-11), a célula das métricas tinha um caminho de arquivo colado no meio do código (`visto /home/.../teste-fracao-clientes.ipynb|= ...`), que dava erro de sintaxe; foi corrigido em 2026-11-19 (D-085). A tabela abaixo continua valendo só para `n = 200`, `k = 4` e `τ = 0.5`:

| `m` | Clientes/rodada | Clusters finais | 1ª rodada com 4 clusters | ARI final |
|---|---|---|---|---|
| 100% | 200 | 4 | 1 | 1.000 |
| 50% | 100 | 4 | 11 | 1.000 |
| 25% | 50 | 4 | 20 | 1.000 |
| 10% | 20 | 6 | não atingiu | 0.987 |

Nenhum cluster misturou grupos reais (pureza 1.0 em todos). Com `m = 10%`, 1% dos clientes ainda não tinha sido sorteado na rodada 50 (cobertura 0.99), então a clusterização não terminou. Isso mostra que a rapidez da convergência segue a cobertura (4.1, 4.5), mas com uma só seed, a diferença exata entre os `m` pode ser ruído de amostragem. Custos observados: a rodada 0 com `m = 100%` calcula 19.900 cossenos entre vetores de ~1,6 M de parâmetros, e o script grava `psi.pkl` (~1,3 GB) a cada rodada.

**Busca de τ (seção 5 do mesmo notebook).** A execução abaixo é de antes da lista `KS` (D-029): Rotated MNIST, `n = 200`, `k = 4`, 50 rodadas, seed 0, `m` = 100%, 25% e 10%, `τ` em 0.05, 0.25, 0.5, 0.75 e 1.0 mais 6 bisseções (D-026). O critério é o ARI final contra os 4 grupos reais. Execução de 2026-11-06 (33 execuções, 1 seed, GPU):

| `m` | Clusters finais no ótimo | ARI máx | Intervalo de `τ` ótimo avaliado | `τ` sugerido (centro) | Borda inferior em | Borda superior em |
|---|---|---|---|---|---|---|
| 100% | 4 | 1.000 | 0.344 a 0.906 | 0.625 | (0.3125, 0.3438] | [0.9062, 0.9375) |
| 25% | 4 | 1.000 | 0.344 a 0.906 | 0.625 | (0.3125, 0.3438] | [0.9062, 0.9375) |
| 10% | 6 | 0.987 | 0.312 a 0.906 | 0.609 | (0.2812, 0.3125] | [0.9062, 0.9375) |

- **`τ` baixo demais** (≤ 0.25 com `m` = 100% e 25%): tudo se funde num cluster só (ARI 0, pureza 0.25). Em 0.3125 sobram 2 ou 3 clusters, com grupos misturados (fusão irreversível, 4.9). Com `m` = 10% já em 0.05 há só 3 clusters, porque nem todos os clientes foram sorteados.
- **`τ` alto demais:** em 0.9375 já há mais clusters que grupos (5, 9 e 11 para `m` = 100%, 25% e 10%), sem misturar grupos (pureza 1.0). Em `τ = 1.0` nenhum par se funde (200 clusters, ARI 0), como previsto em 4.9.
- **Faixa ampla:** os `τ` de 0.34 a 0.91 dão a mesma partição nos três `m`, então neste cenário o `τ = 0.5` do artigo e o `τ = 0.9` atual do notebook estão dentro da faixa, e a faixa não depende de `m`. As bordas são conhecidas só até o vizinho avaliado (as bisseções pararam em 6 passos, com intervalos de ~0.03).
- Com `m` = 10% o ARI máximo é 0.987 e há 6 clusters, pelo mesmo motivo da tabela acima: clientes ainda não sorteados na rodada 50. Isso é efeito de `m`, não de `τ`.
- Só uma seed: as bordas podem mudar com outra partição dos dados.

**Smoke tests da divisão pelo CFL (`StoCFL-FCC+CFL-split.py`, experimental).** Executados em 2026-11-12 (D-058, D-059).

- **Montagem:** Rotated MNIST, `n = 40`, `k = 4`, `m = 100%`, 40 rodadas, seeds 0 e 1, `ε1 = 0.09`, `ε2 = 0.146` e `γ_max = 0.5`. Foram 20 execuções de ~10 min, 3 em paralelo na GPU, em três cenários: tudo fundido (`τ = 0.25`), um par de rotações encadeado (`τ` = 0.28 e 0.26) e controle (`τ = 0.6`).
- **O CFL dividiu os clusters encadeados exatamente entre as rotações,** com `α_cross^max` de −0,14 a −0,67.
- **Sem memória (`none`), as partes voltaram ao mesmo cluster na rodada seguinte** quando o cosseno entre os centros delas na âncora inicial passava de `τ`.
- **Com o `Ψ` recalculado no modelo global treinado (`reanchor`) ou com *cannot-link*,** a partição chegou aos 4 grupos certos, e a acurácia do modelo do cluster de cada cliente subiu de 0,655 para 0,86 (tudo fundido) e de 0,835 para 0,89 (par encadeado), contra 0,894 no controle.
- **Na âncora treinada, os cossenos entre rotações ficaram negativos** (de −0,09 a −0,24), e o `reanchor` deu o mesmo resultado que o *cannot-link*.
- **A regra do artigo para `ε1` (0,033) não dispara:** a norma média estaciona em ~0,049.
- **Onde estão os dados:** números, cortes e a leitura na [hipótese da divisão](estudos/hipotese-stocfl-divisao-cfl.md), seção 13. Os resultados estão em `logs/resultados-divisao-cfl-smoke.json.gz` (fora do git). Os logs (24 pastas, 499 MB) foram apagados. O notebook [notebooks/divisao-cfl/grade-mnist.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/grade-mnist.ipynb) replota tudo a partir do JSON, inclusive a evolução dos clusters como linha do tempo, com as fusões do StoCFL e as divisões do CFL (D-060, D-062).

**Os mesmos smoke tests em MNIST sem rotação, com grupos de classes** (`--label_groups 1`, padrão de testes desde a D-061). Foram 20 execuções com `τ` = −0.3, −0.22 e 0.5, `ε1 = 0.07` e `ε2 = 0.378`. O CFL separou sempre grupos inteiros de classes. Com *cannot-link*, a acurácia do cenário tudo fundido subiu de 0,865 para 0,957, contra 0,978 do controle; o `reanchor` não impediu a volta numa seed, porque com `τ` negativo os cossenos entre grupos continuam acima dele. No par encadeado, o pré-filtro do `Ψ` não disparou. Detalhes na seção 14 da [hipótese da divisão](estudos/hipotese-stocfl-divisao-cfl.md); resultados em `logs/resultados-divisao-cfl-classes.json.gz`; os logs foram apagados.

**Servidor na GPU (`--gpu_server 1`), em 2026-11-14** (D-066). Comparado com `--gpu_server 0` em Rotated MNIST, `n = 40`, `k = 4`, seed 0, 4 rodadas, `--train 1`, em três montagens: `τ = 0.5` com `reanchor` (sem divisão), e `τ = 0.25` com `ε1 = 100`, `ε2 = 0` e `γ_max = 0.1`, para forçar divisões, com `reanchor` e com `cannot_link`. Nas três, as partições de todas as rodadas, as divisões (rodada, cluster, lados, aceitação), as reancoragens, as fusões bloqueadas e as acurácias de todos os clientes foram iguais. O `α_cross^max` diferiu em até 6e-14, as normas do critério em até 3e-5 (relativo), os cossenos de `Ψ` em até 5e-7, e os cossenos entre centros do `cos_rec.log` em ~1e-5, porque o código anterior calcula em float32 na CPU (erro de até ~3e-5, como na verificação do Dirichlet acima) e o novo, em float64. Com `n = 40`, o pico de RAM caiu de 5,9 GB para 2,5 GB. O tempo por rodada com `n = 240` ainda não foi medido, porque a grade da D-064 ocupava as duas máquinas. Os logs dos testes foram apagados.

**Grade da divisão no MNIST com rótulos Dirichlet, em 2026-11-13 e 14** (D-064 a D-067). Foram 80 execuções (`α` = 0.5 e 1.0, `n = 240`, `τ` = 0.8 e 0.84683, seeds 0 a 4, 50 rodadas, as 4 variantes), 21 delas na segunda máquina. Resultados e leitura na seção 15 da [hipótese da divisão](estudos/hipotese-stocfl-divisao-cfl.md). Notebook [notebooks/divisao-cfl/grade-mnist.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/grade-mnist.ipynb), com JSON em `logs/resultados-divisao-cfl-dirichlet.json.gz` (13,5 MB). O `nosplit` bate com a mesma configuração da grade do dropout (sem dropout, `m = 100%`): com `τ = 0.84683`, a acurácia ponderada do cluster deu 0,9126 e 0,9042 (`α` = 0.5 e 1.0), contra 0,912 e 0,904 lá. Os logs (80 pastas, 3 incompletas e 80 saídas padrão, 1.115 MB) foram apagados. As cópias na segunda máquina (`~/stocfl-remoto/`) não foram apagadas.

**Grade da divisão no CIFAR-100 com as 5 seeds** (D-084). O notebook [notebooks/divisao-cfl/grade-cifar100.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/grade-cifar100.ipynb) lê só os JSONs da D-072 (`nosplit`, seeds 0 a 2), da D-073 (as outras variantes, seeds 0 a 2, só o par `ε` escolhido) e da D-083 (seeds 3 e 4). Ele confere que a grade fica completa (80 execuções) e mostra a nota da D-073, a evolução por rodada, os finais por seed e as divisões. Não tem o ARI nem o critério do CFL do notebook do MNIST, porque o gabarito do CIFAR-100 não está nos JSONs.

**Smoke tests no CIFAR-100 com rótulos Dirichlet, em 2026-11-14** (D-071). `StoCFL-FCC+CFL-split.py --dataset cifar100 --dirichlet_alpha 0.5` (só esse script), `n = 100`, 5 rodadas, seed 0, `CNN_CIFAR100`. Um Monte Carlo de 40 sorteios (nosplit; `τ`, `lr`, épocas, batch) não achou configuração que aprenda: o melhor global ficou em 0,037 (`lr` de 0,035 e 0,043, perto do teto do intervalo, 0,05; o piloto com `lr = 0,05` e 2 épocas divergiu). A acurácia ponderada pela distribuição de rótulos do cliente (0,05 a 0,12) premia clusters de um cliente só (91 a 100 clusters em 100 clientes), e no teste balanceado cai para 1–2%. O sorteio escolhido (`τ = 0.5159`, `lr = 0.04259`, 3 épocas, batch 32) deu 0,116 ponderada, 0,023 balanceada e 0,037 global. Smoke das 4 variantes (`ε1 = 0.3`, `ε2 = 0.6` provisórios, `γ_max = 0.5`): com `τ = 0.5159` nenhum cluster é encadeado (candidatos = 0 em todas as rodadas), então o CFL não entra e as 4 variantes dão o mesmo resultado; com `τ = 0.40`, há 2 a 3 candidatos por rodada, o critério dispara nas rodadas 1 a 3 e as divisões são aceitas (1 a 2 por rodada), com a acurácia ponderada em 0,1135 a 0,1153 contra 0,1154 do nosplit. Cinco rodadas não bastam para avaliar a qualidade em 100 classes; o que o teste mostra é a mecânica, na linha do tempo. Dados em `logs/resultados-cifar100-smoke.json.gz` (50 KB, fora do git); os logs locais foram apagados.

**Grade da divisão no CIFAR-100 com rótulos Dirichlet, de 2026-11-14 a 16** (D-072). 72 execuções (`n = 240`, 50 rodadas, `α` = 0.5 e 1.0, `τ` = 0.4426, 0.5847 e 0.7269, seeds 0 a 2, as 4 variantes), em 38,8 h nas duas máquinas, sem falhas, com o orquestrador `logs/orquestracao-dir/orquestrar_cifar100.py` e um vigia no `cron` (removido no fim). O critério do CFL **não disparou em nenhuma execução**: houve clusters encadeados com os dois `τ` menores, mas os `ε` calibrados pelo método da D-064 (`ε1 = 0.14`, `ε2 = 2.283`) ficaram fora do alcance, porque as normas dos clusters encadeados e dos não encadeados se sobrepõem; com `τ = 0.7269`, nenhum cliente se juntou a outro. Quase todo cliente fica sozinho (209 a 240 clusters), e os modelos de cluster perdem para o global (0,140 e 0,097 contra 0,153 a 0,154 do global na acurácia ponderada). Tabela e leitura na seção 16 da [hipótese da divisão](estudos/hipotese-stocfl-divisao-cfl.md). Resultados em `logs/resultados-divisao-cfl-cifar100.json.gz` (45 MB, fora do git), com o recall por classe só das rodadas 41 a 50; os logs (72 pastas, 2,4 GB, e as saídas padrão, 4 GB, na local; 43 pastas e saídas, 3,9 GB, na remota) foram apagados. As partições `datasets/rotated_cifar100_240_*` (4,3 GB em cada máquina) ficaram.

**Monte Carlo de `ε1` e `ε2` e nova grade no CIFAR-100, desde 2026-11-16** (D-073, em execução). São 40 pares (`ε1`, `ε2`) com as 3 variantes em `α = 0.5`, `τ = 0.4426` e seed 0, 120 execuções no total, e depois 33 execuções novas da grade com o par escolhido. Rodam com o orquestrador `logs/orquestracao-dir/orquestrar_eps_cifar100.py` e um vigia no `cron`. O resultado aparece no artefato "Escolha de ε no CIFAR-100" (<https://claude.ai/artifact/E8DXfD7VmeSmrTEvr6EWDh>, D-075), que o gerador `relatorio_eps_cifar100.py` alimenta. Quando o orquestrador grava o `.fim`, o vigia chama o `pos-fim-eps-cifar100.sh`. Ele gera o relatório e o JSON (`logs/resultados-eps-cifar100.json.gz`), publica o artefato por uma sessão headless do Claude Code e tira o vigia do `crontab`. Os logs ficam para serem conferidos e apagados numa sessão com o usuário (política 7). Há um backup das 65 execuções prontas até 2026-11-17 18:15 em `logs/backup-d073-20261117/` (5,3 GB), que também sai nessa limpeza.

**Avaliação sem testes repetidos (D-074), em 2026-11-17.** No Monte Carlo acima, uma rodada levava ~60 s: ~13 s de treino, ~31 s testando cada cluster e o global, e ~16 s no `evaluate_clients` e no resto. Com ~220 a 240 clusters, eram ~720 passadas pelo teste de 10.000 imagens, dois terços delas repetidas (4.12 #11). A versão nova foi comparada com a antiga com os mesmos argumentos: todos os `.pkl` byte a byte e os logs sem as horas. Deram iguais as quatro montagens no MNIST:
- `k = 4`, metade dos clientes e `--split 0`;
- a divisão dos smoke tests;
- divisões forçadas, com `reanchor` e com `cannot_link`.

O CIFAR-100, na configuração do Monte Carlo, também deu igual. Ele rodou em 2 rodadas na CPU, porque na GPU, ocupada pelo Monte Carlo, o teste ficou sem memória. Foram 5 divisões aceitas com `cannot_link`, e o tempo caiu de 1.857 s para 686 s. Os scripts e a saída estão em `logs/orquestracao-dir/teste-d074/`. Desde 18:40, as execuções do D-073 usam a versão nova. A primeira delas, na segunda máquina, levou 1.432 s, com ~27 s por rodada (de 25 a 29 s), contra ~2.980 s e ~60 s antes, um ganho de 2,1 vezes.

**Uma execução por máquina.** Na grade da D-064, 3 execuções ao mesmo tempo na local levaram ~200 s por rodada (`α = 1.0`, `τ = 0.84683`), contra 12,4 s de uma sozinha (D-049) e 6,3 s na segunda máquina, que roda uma por vez. Cada processo abre 16 threads do torch, o que dá ~49 threads prontas em 24 CPUs, e o swap fica cheio (~20 GB de RAM por execução com o servidor na CPU). O rendimento cai ~5 vezes. Rode uma execução por máquina, como já mostrava a medição de execuções em paralelo na GPU da D-043 (duas juntas levaram 150 s e 197 s, contra 69 s de uma sozinha).

**Terceira máquina e determinismo entre máquinas, em 2026-11-18** (D-076). A máquina `10.126.1.150` (RTX 2070 SUPER, 8 GB; 15 GB de RAM) tem o ambiente em `~/stocfl-remoto/`, com o torch 2.14.1+cu126, porque o driver 550 não roda o 2.15.0 (CUDA 13). Ela fica para as próximas simulações, e um job que falhe nela por falta de memória vai para outra máquina. No job da grade da D-073 em 3 rodadas, usou 7,66 GB de VRAM e levou 116 s, contra 121 s na local e 79 s na segunda máquina. Em 50 rodadas com `cannot_link` (~234 clusters), estourou a VRAM na rodada 5, no `cosine_matrix`, por fragmentação; com `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, terminou em 2.071 s com pico de 7,95 GB, sem margem. Rode nela sempre com essa variável. Duas execuções iguais nela deram todos os `.pkl` e o log (sem as horas) idênticos, em 3 e em 50 rodadas. Entre máquinas, na mesma configuração, as partições e as decisões (fusões, candidatos, divisões) das rodadas 0 a 2 foram iguais, mas os números diferem em ponto flutuante (normas do critério em até 3,5e-3, cossenos de `Ψ` em até 1,9e-3). A local e a segunda máquina já diferem entre si do mesmo jeito, na rodada 0. Ou seja, o `setup_seed` (com `cudnn.deterministic`) deu repetição bit a bit na máquina nova, mas não garante igualdade entre GPUs ou versões do torch diferentes. A repetição bit a bit na local e na segunda máquina ainda não foi medida. Duas execuções da mesma configuração em máquinas diferentes podem se afastar nas rodadas seguintes. No cenário de 50 rodadas acima, a máquina nova e a segunda se separaram na rodada 5 (3 divisões contra 4), mas terminaram com os mesmos 234 clusters e 25 divisões, e a nota da D-073 diferiu em 0,0004 (−0,0138 contra −0,0142), ~10 vezes menos que entre as seeds 1 e 2.

**Teste cruzado entre as máquinas (D-079), 2026-11-18.** As 9 configurações (`α = 0.5`, `τ = 0.4426`, seeds 0 a 2, as 3 variantes, os `ε` da D-073) rodam nas 3 máquinas, cada job numa máquina fixa (política 9), para comparar a diferença entre máquinas com a diferença entre seeds. O orquestrador e o relatório estão em `logs/orquestracao-dir/cruzado/`, e o relatório está em `relatorio-cruzado.txt`. **Resultado (concluído em 2026-11-18):** o desvio entre máquinas é de 7% a 20% do desvio entre seeds, nenhuma máquina tem viés e a ordem das variantes (reanchor > none > cannot_link) é a mesma nas três. A máquina não muda as conclusões. Os resultados estão em `logs/resultados-cruzado-cifar100.json.gz`, gerado por `cruzado/json_cruzado.py`.

**Seeds 3 e 4 da grade do CIFAR-100 (D-083), em execução desde 2026-11-19 06:46.** Completa a grade da D-073 até 5 seeds, como a do MNIST (D-064): os 4 cenários (`α` 0.5 e 1.0 × `τ` 0.4426 e 0.5847) e as 4 variantes, com os `ε` da D-073 e 50 rodadas, 32 execuções nas 3 máquinas. Cada job tem uma máquina fixa no `plano.json`. Se a 2070 ficar sem memória, o job vai para a fila da local ou da remota, a que tiver menos jobs pendentes, e a substituta fica no registro. O orquestrador, o vigia e o relatório estão em `logs/orquestracao-dir/seeds34/`. No fim saem o `relatorio-seeds34.txt`, com a nota por cenário e variante nas 5 seeds (as seeds 0 a 2 vêm dos JSONs da D-072 e da D-073), e o `logs/resultados-seeds34-cifar100.json.gz`.

**Convergência do `reanchor` no CIFAR-100 com 100 rodadas (D-086 a D-088).** Na grade de 50 rodadas e 3 épocas, a acurácia ponderada do global ainda sobe ~3 pontos a cada 10 rodadas na rodada 50 (0,160 no `nosplit` de `α = 0.5`, `τ = 0.4426`, seed 3). Para ver quando os modelos convergem, o `reanchor` rodou nos 4 cenários, só na seed 0 (D-087; a D-086 tinha as seeds 0 a 4), com `--com_round 100 --epochs 5` e o resto da D-083. **Com 5 épocas, o treino divergiu nos 4 jobs.** A loss virou NaN, e as acurácias caíram para ~0,0099, o acaso em 100 classes. O global divergiu nas rodadas 62, 54, 89 e 42 (`α`/`τ` = 0.5/0.4426, 0.5/0.5847, 1.0/0.4426 e 1.0/0.5847), e o último job foi interrompido na rodada 58. Antes de divergir, o global chegou a 0,18 na rodada 50 (~0,15 com 3 épocas) e a 0,19–0,21 depois. Nas rodadas 41 a 50, a nota de `α` 0.5 ficou positiva (+0,006 e +0,004). A rede não tem BatchNorm nem recorte de gradiente. Resultados em `logs/orquestracao-dir/conv100/relatorio-conv100.txt` e `logs/resultados-conv100-cifar100.json.gz` (9,5 MB), com os cossenos dos Ψ NaN gravados como `null`. **Com 3 épocas (D-088, 2026-11-19 18:05 a 19:55)**, os 4 cenários rodaram de novo com 100 rodadas, mantendo o tamanho das atualizações sobre o qual os `ε` da D-073 foram calibrados, e nenhum divergiu. As rodadas 41 a 50 repetem a nota da grade de 50 rodadas. **O global não convergiu em 100 rodadas:** chega a 0,210–0,216 na rodada 100 e ainda sobe ~0,8 ponto a cada 10 rodadas, um pouco menos que antes (~1,2 entre as rodadas 51 e 70). O cluster sobe mais rápido (1,4 a 1,8 ponto a cada 10 rodadas no fim). Com `α` 0.5, ele alcança o global: a nota das rodadas 91 a 100 é +0,0002 (`τ` 0.4426) e −0,0019 (`τ` 0.5847). Com `α` 1.0, ela vai de −0,048/−0,054 (rodadas 41 a 50) para −0,039/−0,041. Quase todo cliente continua sozinho (232 a 240 clusters). Relatório em `logs/orquestracao-dir/conv100e3/relatorio-conv100e3.txt`; resultados em `logs/resultados-conv100e3-cifar100.json.gz` (17,6 MB), conferidos contra os logs. Desde a D-089, os dois JSONs guardam o recall dos clusters de todas as rodadas (`cluster_recall`), para que a nota de 10 em 10 rodadas possa ser recalculada.

**Convergência com 200 rodadas (D-089), de 2026-11-19 22:57 a 2026-11-20 03:03.** O smoke test da D-088 rodou com `--com_round 200`, e cada job usou a máquina dele na D-088 (o `plano.json` foi copiado). Orquestrador, vigia e relatório em `logs/orquestracao-dir/conv200/`. No fim saem o `relatorio-conv200.txt`, com a nota, o global e o cluster por bloco de 10 rodadas, e o `logs/resultados-conv200-cifar100.json.gz`. O vigia também confere o JSON contra os logs e executa o notebook [notebooks/divisao-cfl/convergencia-cifar100.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/convergencia-cifar100.ipynb), que lê os JSONs das D-086/D-087, D-088 e D-089 e mostra a nota por bloco de 10 rodadas, a divergência com 5 épocas e a comparação entre 100 e 200 rodadas na mesma máquina. **Resultado:** 4 de 4 jobs, sem falhas. As 100 primeiras rodadas repetem as da D-088 (diferença máxima de 5e-7), e o JSON bate com os logs (5e-7). **O global ainda não convergiu em 200 rodadas:** a acurácia ponderada dele chega a 0,245–0,263 na rodada 200 e sobe ~0,3 ponto a cada 10 rodadas no fim. A nota passa a positiva depois da rodada ~100 com `α` 0.5 (+0,056 e +0,049 nas rodadas 191 a 200) e depois da ~160 com `α` 1.0 (+0,009 e +0,013). Essa subida não vem da divisão: com `α` 0.5 e `τ` 0.5847 não houve nenhuma divisão nem reancoragem em 200 rodadas, e a nota subiu quase igual à de `τ` 0.4426. Ela vem dos modelos de cluster dos clientes sozinhos (237 a 240 clusters na rodada 200), que se especializam nos próprios rótulos; no teste balanceado, eles ficam em 0,04–0,05. **O critério do CFL para de disparar no fim:** com `α` 0.5 e `τ` 0.4426, a norma máxima mediana dos candidatos sobe de 0,67 (rodadas 1 a 20) a ~1,6 (61 a 100) e cai a 0,14 (181 a 200), abaixo do `ε2` (0,3377), e os disparos por bloco de 20 rodadas caem de 95 para 0 depois da rodada ~160; com `α` 1.0 e `τ` 0.4426, não há candidatos depois da rodada 80. Com `α` 0.5 e `τ` 0.5847, o cluster 122 (clientes 122, 180 e 219) tem norma NaN desde a rodada 150, uma divergência local mesmo com 3 épocas; o global não é afetado.

**`nosplit` com 200 rodadas e os `ε` nas rodadas finais (D-090), de 2026-11-20 09:16 a 13:12.** A D-089 não tem referência sem divisão depois da rodada 50, então não separa o efeito da divisão do efeito do treino longo. Os 4 jobs da D-089 rodam com `--split 0`, cada um na máquina do `reanchor` dele (o `plano.json` da D-089 com a variante trocada). Até a primeira divisão aceita, o `nosplit` e o `reanchor` são iguais, e com `α` 0.5 e `τ` 0.5847, sem nenhuma divisão, devem ser iguais nas 200 rodadas. Orquestrador, vigia e relatório em `logs/orquestracao-dir/conv200ns/`. No fim saem o `relatorio-conv200ns.txt`, com a nota, o global e o cluster do `nosplit` e a diferença `reanchor` − `nosplit` por bloco de 10 rodadas, e o `logs/resultados-conv200ns-cifar100.json.gz`. O vigia confere o JSON contra os logs e executa o notebook [convergencia-cifar100.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/convergencia-cifar100.ipynb), que ganhou a comparação com o `nosplit` e a aplicação dos 40 pares do Monte Carlo da D-073 às normas das 200 rodadas. **Por que não um Monte Carlo de `ε` nas rodadas finais:** com as normas do `reanchor` da D-089, nas rodadas 151 a 200 nenhum dos 40 pares dispara, porque a norma máxima mediana dos candidatos (0,15) fica abaixo do menor `ε2` sorteado (~0,3); nas rodadas 101 a 150, 18 dos 40 disparam, no máximo em 22% dos candidatos. Só o cenário `α` 0.5, `τ` 0.4426 tem candidatos depois da rodada 100, com ~5 dos 240 clientes neles, um efeito pequeno demais na nota para separar os pares acima do ruído entre seeds. **Resultado:** 4 de 4 jobs, sem falhas, com o JSON igual aos logs (5e-7). Com `α` 0.5, `τ` 0.5847, sem divisões, o `nosplit` repete o `reanchor` (5e-7). **A nota positiva do fim aparece também sem divisão:** a do `nosplit` cai até as rodadas 61 a 70 (−0,021 a −0,062) e volta a subir, até +0,048/+0,049 com `α` 0.5 e +0,006/+0,013 com `α` 1.0 nas rodadas 191 a 200. A diferença `reanchor` − `nosplit` nessas rodadas é +0,0080 (`α` 0.5, `τ` 0.4426, 275 divisões), 0, +0,0029 (`α` 1.0, `τ` 0.4426, 111 divisões) e +0,0001 (13 divisões). Quase toda a nota da D-089 vem do treino longo.

**Grade de 200 rodadas para escolher a estratégia de divisão (D-091), abortada em 2026-11-20 22:57, com 9 de 24 jobs.** Os 4 cenários, as 4 variantes e as seeds 0 e 1, com 200 rodadas, 3 épocas e os `ε` da D-073. A seed 0 reaproveita o `reanchor` da D-089 e o `nosplit` da D-090, então rodam 24 jobs. As 4 variantes de um cenário e seed rodam na mesma máquina, para que a comparação com o `nosplit` seja pareada também na máquina. As partições de `α` 1.0 das seeds 0 e 1 foram geradas na 2070, com o hash igual ao das outras máquinas. **Critério, registrado antes de rodar:** a diferença pareada para o `nosplit` na acurácia ponderada do cluster, nas rodadas 191 a 200. Em cada `τ`, vence a variante acima do `nosplit` em todas as seeds nos 2 `α`. Com 2 seeds, são 4 pares por `τ`, um critério de sinal. Na grade de 50 rodadas com 5 seeds, o `reanchor` fica acima do `nosplit` nas 5 seeds com `τ` 0.4426 (+0,0024 e +0,0038), e o `cannot_link` fica abaixo. Orquestrador, vigia e relatório em `logs/orquestracao-dir/grade200/`. O usuário abortou a grade depois de perguntar pela pureza dos clusters, que não era medida. Terminaram os 8 jobs da seed 0 e 1 da seed 1. Na prévia da seed 0 (rodadas 191 a 200, `τ` 0.4426), o `reanchor` fica a +0,0080/+0,0029 do `nosplit`, o `cannot_link` a +0,0070/+0,0019 e o `none` a ~0. Os 9 jobs completos estão em `logs/resultados-grade200-cifar100.json.gz`, conferido contra os logs, e os logs foram apagados.

**Clusterização contra um gabarito (D-092), desde 2026-11-20.** Para medir a eficiência da clusterização do StoCFL, e não a acurácia, o `--label_groups 1` passou a valer também no CIFAR-100, com `k` grupos disjuntos de superclasses (`pre_process_superclass_groups`). As partições com `n = 240` e seeds 0 a 4 foram geradas e conferidas por `logs/orquestracao-dir/gabarito/gerar_particoes.py`: MNIST com `k = 4` e CIFAR-100 com `k = 4` e `k = 20`. Cada cliente tem só classes do próprio grupo, e o teste de cada grupo tem exatamente as classes dele. **Sem treino basta:** o `Ψ` é o deslocamento a partir da âncora inicial, observado uma vez por cliente, e a âncora só muda no `reanchor`. Com todos os clientes na rodada 0, a partição do `nosplit` não depende do treino. Com `--train 0`, o CIFAR-100 Dirichlet (`α` 0.5, `τ` 0.4426, seed 0, 20 rodadas) deu a mesma partição da execução treinada da D-072 nas 20 rodadas, em 30 s. **Prévia na seed 0:** com grupos disjuntos e IID dentro do grupo, os `Ψ` separam os grupos perfeitamente nas três montagens (AUC 1,000 entre pares do mesmo grupo e de grupos diferentes), e com `τ` 0.3 o StoCFL recupera o gabarito (ARI 1,000). Os cossenos dentro do grupo têm mediana de 0,84 (CIFAR-100, `k = 4`) a 0,99 (MNIST), e entre grupos o máximo é −0,14 a −0,18 (`k = 4`) e 0,106 (CIFAR-100, `k = 20`).

**Varredura com mistura graduada (D-093), desde 2026-11-20.** Como os grupos disjuntos são separados perfeitamente, a flag `--mix q` borra os grupos aos poucos: uma fração `q` das amostras de cada cliente vem do conjunto todo, de `q = 0` (grupos disjuntos, non-IID) a `q = 1` (IID). Com `q = 0`, o código novo gera as mesmas partições, conferidas pelo hash dos rótulos e pelos tensores. A sobra da divisão da parte compartilhada de cada grupo vai para clientes sorteados. Na primeira versão ela ia sempre para os primeiros clientes, o que dava a eles até 20 imagens a mais, de outros grupos. A varredura roda o StoCFL sem treino nas 3 montagens (MNIST `k = 4`, CIFAR-100 `k = 4` e `k = 20`), com `q` de 0 a 1 de 0,1 em 0,1, as seeds 0 a 4 e `τ` de −0,5 a 0,95 de 0,05 em 0,05, com 20 rodadas e `n = 240`: são 4.950 execuções de ~10 s, até 3 por vez dentro de um orçamento de memória da GPU de cada máquina (o MNIST chega a ~9,3 GB e o CIFAR-100 a ~4 GB). Desde a D-094, cada grupo (montagem, `q`, seed) roda inteiro numa das 3 máquinas, pelo `plano.json`, e as remotas geram e conferem as próprias partições (o relatório confere o hash dos rótulos contra a local). O vigia da local traz os resultados delas para `remotas/` e `pastas/`.

**A mesma varredura no CIFAR-10 (D-095), em seguida.** O CIFAR-10 sem rotação, com os 4 grupos de classes do MNIST ({avião, carro, pássaro}, {gato, cervo}, {cachorro, sapo} e {cavalo, navio, caminhão}), fica entre o MNIST e o CIFAR-100 em dificuldade e permite comparar os três com `k = 4`. São `q` de 0 a 1, seeds 0 a 4 e os mesmos 30 `τ`: 1.650 execuções. Cada máquina começa quando termina a varredura da D-093, e o plano parte do fim estimado dela em cada uma (46 grupos na local e 9 na 2070; a remota fica sem jobs, porque é a última a ficar livre). O CIFAR-10 foi baixado na local (md5 `c58f30108f718f92721af3b95e74349a`) e copiado para as remotas. Os scripts estão em `logs/orquestracao-dir/gabarito-cifar10/`, e o resultado vai para `logs/resultados-gabarito-cifar10.json.gz`. Mede o AUC dos `Ψ` para separar pares do mesmo grupo, o ARI, o NMI, a pureza e a pureza inversa, a precisão, a revocação e o F1 dos pares, a cobertura e a homogeneidade dos rótulos. As partições são geradas e conferidas por `logs/orquestracao-dir/gabarito/gerar_particoes.py`, e o orquestrador, o vigia e o relatório estão na mesma pasta. No fim saem o `relatorio-gabarito.txt` e o `logs/resultados-gabarito-stocfl.json.gz`. O notebook fica em `notebooks/clusterizacao/`.

**StoCFL com a divisão pelo CFL contra o gabarito (D-096), desde 2026-11-21.** A varredura da D-093 roda sem treino e por isso só mede o StoCFL. O CFL divide pelas normas dos updates, então precisa do treino, e como só divide, só pode ajudar onde o StoCFL junta grupos diferentes (abaixo da faixa boa de `τ`: os `τ` com ARI médio ≥ 0,9 na varredura, definição precisa na D-105). São 144 execuções com treino e 50 rodadas, nas 3 montagens, com `q` 0, 0,5, 0,8 e 0,9, seeds 0 a 2 e dois `τ` tirados da D-093: o fundido, em que o StoCFL junta tudo (o maior `τ` da grade abaixo da faixa boa com ARI médio ≤ 0,05), e o ótimo. Primeiro rodam as `nosplit`, depois os `ε` são calibrados nelas por montagem (método da D-064) e, por fim, rodam as `reanchor`. O orquestrador, o vigia e o relatório estão em `logs/orquestracao-dir/gabarito-cfl/`, e o JSON sai em `logs/resultados-gabarito-cfl.json.gz`.

**Resultado da D-096 (incompleto).** Terminaram 117 das 144 execuções: as 72 `nosplit` e 45 `reanchor`. Na fase `reanchor`, o padrão do `pgrep` do orquestrador não achava o processo e lançava duplicatas, que davam OOM (o erro está na D-096). Com o `τ` ótimo, o CFL quase não divide, e o ARI e a acurácia ficam iguais aos do StoCFL. No MNIST com o `τ` fundido, o `reanchor` recupera parte dos grupos (ARI 0,497 com `q = 0` e 0,667 com `q = 0,5`, contra 0 do `nosplit`). No CIFAR-100, o CFL não dividiu nenhuma vez, porque o `ε2` calibrado (2,564 e 1,323) ficou acima da maior norma do cluster de 240 clientes (~1,45). O JSON `logs/resultados-gabarito-cfl.json.gz` (18 MB) foi conferido. A D-098 substitui as duas.

Na D-096, o StoCFL e o CFL ligam o `expandable_segments` do PyTorch nas 3 máquinas. O MNIST com os 240 clientes num cluster só passou de 15 GB na 5060 Ti por fragmentação, já na rodada 6. A opção só muda como a memória é reservada, e não os números (D-076).

**CFL isolado contra o gabarito (D-097), depois da D-096.** Para comparar a combinação com os algoritmos isolados, o `StoCFL-FCC+CFL-split.py --stocfl 0` roda o CFL sozinho: um cluster com todos os clientes na rodada 0 e só as divisões do CFL. Usa as mesmas montagens, `q`, seeds, treino e `ε` (os calibrados na D-096). Não depende de `τ`, então são 36 execuções. A pedido do usuário, ele só começa depois do fim da D-096 (`logs/orquestracao-dir/gabarito-cflonly/`), e o JSON sai em `logs/resultados-gabarito-cflonly.json.gz`. O StoCFL isolado é o `nosplit` da D-096, e a combinação é o `reanchor`.

**Resultado da D-097.** As 36 execuções terminaram. No MNIST, o CFL isolado chega a ARI 0,497 com `q = 0` e 0,941 com `q = 0,5`, e divide demais com `q` 0,8 e 0,9 (15 e 30 clusters, ARI 0). No CIFAR-100 fica num cluster (ARI 0), pelo mesmo `ε2` alto da D-096. O JSON `logs/resultados-gabarito-cflonly.json.gz` (2,4 MB) foi conferido.

**Três cenários contra o gabarito (D-098), desde 2026-11-22.** Compara o CFL isolado (`--stocfl 0`), o StoCFL isolado (`nosplit`) e o StoCFL + CFL tardio (`--split 1 --after_split reanchor --split_from 20`: o CFL só a partir da rodada 20 e só nos clusters com cossenos de `Ψ` divergentes), no MNIST `k = 4`, no CIFAR-10 `k = 4` e no CIFAR-100 `k = 4` e `k = 20`, com `q` 0, 0,5, 0,8 e 0,9, o treino da D-096 e 50 rodadas. Os `ε` saem de um Monte Carlo: 40 pares sorteados (`ε1` log-uniforme em [0,02; 0,5] e `ε2` em [0,1; 3,0]), com o CFL isolado, a seed 0 e os 4 `q` (640 execuções), e vale, por montagem, o par de maior ARI médio na rodada 50. Os `τ` (fundido e ótimo) vêm das varreduras da D-093 e da D-095. A grade tem 240 execuções, com as seeds 0 a 2. A fase 1 roda o Monte Carlo e o StoCFL, a fase 2 roda o tardio e o CFL com os `ε` escolhidos, ~2 dias nas 3 máquinas. Os scripts estão em `logs/orquestracao-dir/gabarito-cenarios/`, e os resultados vão para `logs/resultados-gabarito-mc-eps.json.gz` e `logs/resultados-gabarito-cenarios.json.gz`.

**Fim da D-098 e notebook (D-100, D-101).** A simulação terminou em 2026-11-25 com as 880 execuções: 13 jobs de MNIST `k = 4` do remoto tinham esgotado as 3 tentativas por falta de memória (a GPU de 16 GB estava dividida com 3 `mpv` de papel de parede) e foram repetidos no remoto depois de liberar a GPU. Os `ε` escolhidos não mudaram com as 9 execuções `mc-mnist` que faltavam. Os resultados estão em `logs/resultados-gabarito-mc-eps.json.gz` (640 execuções) e `logs/resultados-gabarito-cenarios.json.gz` (240), que guardam, por execução, além da partição, do ARI e das acurácias, o recall por classe, a hora, os clientes sorteados e a perda de teste de cada cluster por rodada (`rodadas`) e os cossenos entre os centros dos clusters por rodada (`cos_clusters`), para que os logs possam ser apagados. O notebook [notebooks/clusterizacao/cenarios-gabarito.ipynb](../projetos/algoritmos/notebooks/clusterizacao/cenarios-gabarito.ipynb) lê só esses dois JSONs e mostra o mapa de `ε1 × ε2` do Monte Carlo, o ARI, o nº de clusters, a pureza (D-106), a completude (D-109) e a acurácia por `q`, a evolução por rodada, as divisões do CFL e uma execução em detalhe (recall por classe, normas do critério e cossenos). Desde a D-104, o notebook abre com um **dicionário** (cinco células Markdown) com os termos do estudo (gabarito, `q`, `τ` fundido e ótimo, `ε1` e `ε2`, `reanchor`, as métricas) e as variáveis e funções do código. **A completude (D-109)** mede a fragmentação que o ARI quase não nota: é `1 − H(cluster | grupo) / H(cluster)` (o `completeness_score` do scikit-learn), vale 1 se nenhum grupo real se espalha por vários clusters e é par da pureza (as duas juntas são a V-measure). Ela **não está nos JSONs**: o notebook a calcula de `particao` (rodada 50) e do gabarito `np.arange(240) * k // 240`, o mesmo do relatório da D-098, e confere esse gabarito recalculando a pureza gravada. Exemplo: no MNIST com `q = 0,9` e `τ` ótimo, o StoCFL termina com 16 clusters (4 grandes e puros e 12 clientes soltos), ARI 0,93 e completude 0,85, porque o ARI conta pares de clientes. Com tudo fundido, a completude vale 1 e a pureza, `1/k`. A página [Métricas contra o gabarito](https://claude.ai/artifact/Nif6xaS9B7t7V19JXCHGAJ) (fonte em [docs/paginas/metricas-clusterizacao.html](paginas/metricas-clusterizacao.html), D-110) explica como o `q`, o `τ`, o ARI, a pureza e a completude se relacionam e o que cada combinação significa.

**Mini cenário do centro que atrai (hipótese 3.3).** O notebook [notebooks/divisao-cfl/centro-atrai.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/centro-atrai.ipynb) mostra, sem treino e de forma determinística, que a fusão por centros junta um cliente sem nenhum par de membros acima de `τ` (D-070). Os `ψ` vêm de matrizes de cossenos escritas à mão (Cholesky), e a fusão roda no `inter_cluster_union` real. A explicação do mecanismo está na [hipótese](estudos/hipotese-stocfl-divisao-cfl.md), seção 3.3, e a descrição do notebook no README do StoCFL.

**Verificação da reorganização (D-103), em 2026-11-25.** Antes de apagar os scripts, o pipeline novo (`executar_pipeline.py`) e o script antigo (`StoCFL-FCC+CFL-split.py`) rodaram com os mesmos argumentos e a mesma seed, e todos os arquivos de saída foram comparados (`.pkl` tensor a tensor e lista a lista, `.log` sem a hora e sem a linha dos argumentos). Os scripts e as saídas ficam em `projetos/algoritmos/logs/verificacao-d103/` (fora do git).

| Caso | Resultado |
|---|---|
| MNIST `k = 4`, grupos de classes, `n = 240`, 4 rodadas, GPU: `stocfl`, `cfl`, `stocfl_cfl_tardio` (`reanchor`, `split_from 1`, com divisões aceitas e rejeitadas e reancoragens), o tardio com `--gpu_server 1` e com `cannot_link`, `stocfl` com `--drop 0.2 --drop_rounds 3` e `m = 50%`, e `--train 0` | Os 10 ou 11 arquivos de cada execução são **idênticos bit a bit** |
| MNIST com `--dirichlet_alpha 0.5` (`k = 1`), tardio | Idêntico |
| CIFAR-100 `k = 4`, grupos de superclasses, 3 rodadas, GPU: `stocfl` e tardio com `--gpu_server 1` | Idêntico, **depois de corrigir um erro do pipeline novo**: o `fixar_sementes` não ligava o `torch.backends.cudnn.deterministic`, que o `setup_seed` antigo ligava, e a acurácia dos clusters diferia a partir da rodada 1. O script antigo, rodado duas vezes, dá o mesmo resultado nas duas |
| CIFAR-100, 2 rodadas, CPU: `stocfl` e tardio | Idêntico |
| Geração das partições (`--process 1`, `n = 8`): rotação do MNIST e do CIFAR-10, grupos de classes do MNIST (com e sem `--mix 0.3`) e do CIFAR-10, superclasses do CIFAR-100, Dirichlet do MNIST e do CIFAR-100 | Os mesmos arquivos, com os mesmos `x` e `y` |

Não foi comparada a GPU com o CIFAR-10 rotacionado em treino, nem execuções longas (50 rodadas); a lógica é a mesma, mas o resultado de uma GPU diferente da desta máquina pode divergir (política 9, D-076).

**Clientes desbalanceados e memória limitada (D-118, D-120), em 2026-11-27.** Para rodar, por exemplo, o MNIST em grupos de classes com clientes de 50 a 600 imagens e 520 KiB de memória, dos quais metade para as imagens (339 por rodada):

```bash
$PY pipelines/executar_pipeline.py --cenario stocfl --dataset mnist --k 4 --label_groups 1 \
    --tam_min 50 --tam_max 600 --memoria_kib 520 --fracao_memoria 0.5 --psi_dados inteiro \
    --n 40 --com_round 50 --num_per_round 40 --batch_size 32 --lr 0.04259 --epochs 3 --tau 0.45 --seed 0 --process 1
```

A pasta de dados é `rotated_mnist_40_0_lg_u50-600` (os tamanhos só mudam com `--process 1`) e a de logs termina em `-lg-u50-600-mem520-f0.5-psiinteiro-tau0.45-nosplit-time-...`. Os `n_i` têm de caber nas fatias da partição: com `n = 240`, no máximo ~189 no `--label_groups` do MNIST e 51 no Dirichlet `α = 0.5` (4.7); por isso o exemplo usa `n = 40`, em que a menor fatia do `--label_groups` tem ~1.134 imagens. A implementação foi conferida com execuções curtas (`n = 8`, 3 rodadas, GPU) contra o código anterior, comparando todos os `.pkl`:

| Caso | Resultado |
|---|---|
| Sem as flags novas: rotação do MNIST (`k = 4`), Dirichlet do MNIST (`α = 0.5`) e o tardio com `--label_groups` (`split_from 1`) | Idênticos bit a bit ao código anterior |
| Limite que cabe todos os clientes (`--memoria_kib 8000 --fracao_memoria 1 --fedavg_ponderado 0`, Dirichlet) | Idêntico bit a bit à execução sem `--memoria_kib` |
| `--fedavg_ponderado 1` com clientes do mesmo tamanho (teste de unidade: 7 modelos, tamanhos 1, 250, 311 e 30.000) | Idêntico bit a bit ao FedAvg sem pesos |
| `--fedavg_ponderado 1` sem memória limitada (passou a valer sempre numa versão intermediária, D-120): rotação, Dirichlet e `--label_groups` | Rotação idêntica (clientes de 30.000); no Dirichlet e no `--label_groups`, `cluster.pkl`, `psi_cos.pkl` e a linha do tempo idênticos e acurácias diferentes. No `--label_groups`, a acurácia do global por grupo foi de [0,86; 0,78; 0,76; 0,75] para [0,91; 0,19; 0,07; 0,88] na rodada 2, porque os grupos de 3 classes têm mais amostras |
| `--tam_min 50 --tam_max 600` com `--label_groups` e `--tam_min 100 --tam_max 3000` com o Dirichlet do CIFAR-100 | Os `n_i` das partições são os de `sortear_tamanhos`, e cada cliente só tem as classes do seu grupo |
| `--memoria_kib 520` no MNIST (limite 339, 3 de 8 clientes acima) e no CIFAR-100 com `--gpu_server 1` (limite 86, 8 de 8 acima), com `--psi_dados inteiro` e `amostra` | Rodam; `memoria.pkl` com o orçamento de 266.240 bytes e o limite certo |
| Tardio com `--psi_dados amostra`, `τ` 0,3 e 0,2, `--eps1 1e9 --eps2 0 --gamma_max 0` (para forçar divisões) | Duas divisões aceitas e duas reancoragens por execução, com o `Ψ` recalculado na amostra da rodada da reancoragem |
| A mesma execução com amostragem, repetida | Idêntica bit a bit |

Os testes de unidade estão em `tests/test_memoria_e_tamanhos.py` (orçamento, amostra, tamanhos, treino com e sem limite, os dois `Ψ`, o FedAvg ponderado e as flags). Não foram feitas execuções longas nem com `n = 240`.

**Simulação com clientes desbalanceados e memória limitada (D-121), desde 2026-11-27.** Só o StoCFL, com `n = 100`, todos os clientes em toda rodada, 520 KiB de memória (metade para as imagens: 339 do MNIST ou 86 do CIFAR por rodada), FedAvg ponderado e os dois modos do `Ψ`. Os grupos de classes (MNIST, CIFAR-10 e CIFAR-100 em 4 grupos, e CIFAR-100 em 20) têm `q` de 0,5 a 0,9 e tamanhos de 50 a 400; o Dirichlet (MNIST, CIFAR-10 e CIFAR-100, `α` 0,5 e 1,0) tem os tamanhos do próprio particionador. Seeds 0 a 3: são 104 configurações dos dados e 208 com o modo do `Ψ`. Três fases, nas duas máquinas (local e esdras), orquestradas fora da sessão (`projetos/algoritmos/logs/orquestracao-dir/memoria/`, vigia no `cron`):

1. **Monte Carlo do `τ`** (20.800 execuções sem treino, 20 rodadas): 100 `τ ~ U[−0,5; 0,95]`; o `τ` de cada configuração é o de maior ARI médio nas 4 seeds, contra o grupo do cliente ou, no Dirichlet, contra o gabarito de Ward das proporções de classes (D-046). Como a partição do StoCFL sozinho não depende do treino (D-092), a fase 3 repete a partição do Monte Carlo no `τ` escolhido, o que a conferência verifica.
2. **Monte Carlo de `lr` e épocas** (120 execuções, 50 rodadas): um par por dataset, no Dirichlet `α = 0,5`, seed 0 e `Ψ` inteiro, com o `τ` da fase 1; 40 pares (`lr` log-uniforme em [0,001; 0,2], épocas em {1, 2, 3, 5}), escolhidos pela média da acurácia, da precisão e do F1 do modelo do cluster, por classe e ponderados pela distribuição de rótulos de cada cliente, nas rodadas 10 a 50.
3. **Simulação** (208 execuções, 50 rodadas): cada configuração com o seu `τ` e o par do dataset.

O resultado vai para o `projetos/algoritmos/logs/resultados-memoria-d121.json.gz` (política 7), plotado no notebook [memoria-d121.ipynb](../projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb) (D-122; uma seção compara a medida V dos dois modos do `Ψ`, D-126, e a última, o benchmark do StoCFL convencional contra o de memória limitada, com os JSONs da D-124, da D-127 e da D-128, D-129). O notebook mostra só a clusterização da fase 3, com a tabela do `τ` usado: as fases 1 e 2 (os Monte Carlo) ficam no JSON, mas não são plotadas (D-133). No Dirichlet, as métricas de clusterização de cada rodada são recalculadas das partições por rodada e do gabarito, porque o JSON só grava as da rodada 50, e a rodada 50 é conferida contra a gravada (D-134). O notebook mostra também a **acurácia do modelo global** (o FedAvg de todos os clientes que o servidor treina ao lado dos clusters, `modelo_global` em `stocfl/servidor.py`) no teste completo, rodada a rodada: o JSON grava a avaliação dele no teste de cada grupo (`global` e `global_recall` em `avaliacao_por_rodada`), e o notebook pondera o recall de cada classe pelo nº de amostras de teste dela, conferindo cada grupo contra a acurácia gravada. No CIFAR-100, todo o treino (as notas, as avaliações por rodada e as perdas de teste, de onde saem a acurácia ponderada, a precisão, o F1 e o global) vem do `dcl` re-simulado na D-127, sem divergência e com a mesma partição, `τ`, dados e máquina, que a célula de leitura confere (D-138); no benchmark, o colapso do global (que a perda de teste dos clusters não mostra) é marcado com × (D-136). Esses 4 JSONs também estão versionados em `logs/`, recompactados em `.json.xz` (94 MB), e o notebook lê o `.xz` quando não há o `.gz`, para plotar num clone do repositório (D-131). As métricas do notebook estão no [dicionário](estudos/dicionario-metricas-d121.md) (D-125), com o sentido de "melhor" de cada uma (a fragmentação é a única em que menos é melhor, e o nº de clusters tem o valor certo `k`); os títulos das figuras repetem as setas. Detalhes, alternativas e o teste do fluxo antes de rodar estão na D-121.

**Resultado (concluída em 2026-11-28; JSON em 2026-11-30).** As 21.128 execuções terminaram sem falha, e a conferência contra os logs deu 0 erros. Com o `τ` escolhido, o StoCFL recupera o gabarito exatamente (ARI 1) até `q = 0,6` nas quatro montagens de grupos (e até 0,7 no CIFAR-100 com 20 grupos), nos dois modos do `Ψ`. Com `q` mais alto, ele fragmenta: no MNIST com `q = 0,9`, ARI 0,34, homogeneidade 0,90 e ~48 clusters; no CIFAR-100 com 4 grupos, ARI 0,81 com `q = 0,8` e 0,08 com `q = 0,9`. O `Ψ` calculado só na amostra empata com o inteiro no MNIST e é pior no CIFAR com `q` alto (CIFAR-100 com 4 grupos, `q = 0,8`: ARI 0,28 contra 0,81). No Dirichlet o ARI contra o gabarito de Ward fica entre 0,29 e 0,49 no MNIST e no CIFAR-10, e perto de zero no CIFAR-100. O Monte Carlo de `lr` e épocas escolheu 5 épocas (o teto sorteado) e `lr` ≈ 0,14 nos três datasets, com o segundo colocado empatado: o intervalo sorteado pode ser estreito demais.

**Controles da D-121 (D-124), desde 2026-11-30.** A D-121 só tem a célula "desbalanceado com limite de memória". Para saber o que cada um custa, rodam três condições novas, também só StoCFL, `n = 100`, 50 rodadas e as 4 seeds, nas 3 máquinas: **dsl** (desbalanceado sem limite: os mesmos clientes, treinando com todos os dados, com o FedAvg ainda ponderado; grupos e Dirichlet, 104 simulações; `τ` e `lr`/épocas da D-121), **bcl** (balanceado com limite: 225 imagens por cliente, 520 KiB, os dois modos do `Ψ`; só grupos; `τ` novo por Monte Carlo) e **bsl** (balanceado sem limite, o StoCFL convencional; os mesmos dados da bcl; `τ` novo, e no MNIST o da bcl, porque 225 imagens não passam do limite de 339). O Dirichlet só entra na dsl, porque o particionador não dá tamanhos iguais. Sem limite de memória, o `Ψ` é o do dataset inteiro, então a partição da dsl deve ser a do `Ψ inteiro` da D-121, e o que a comparação mede é a acurácia. Orquestrado como a D-121, fora da sessão (`projetos/algoritmos/logs/orquestracao-dir/memoria-controle/`, vigia no `cron`); o resultado vai para o `projetos/algoritmos/logs/resultados-controle-d121.json.gz`. Detalhes na D-124.

**Resultado (JSON em 2026-12-01).** 22.344 execuções sem falha e 0 erros na conferência. Com o `Ψ` inteiro, a `dsl` repete a partição da D-121 (104 de 104), como previsto. Com clientes balanceados (225 imagens), o ARI não é pior que o da D-121 em nenhuma montagem e é maior com `q` alto (MNIST `q` = 0,9: 0,64 contra 0,34; CIFAR-10: 0,67 contra 0,46), e `bcl` e `bsl` dão praticamente o mesmo ARI. **A acurácia do CIFAR não vale** sem limite de memória, por causa da divergência abaixo.

**Divergência do treino no CIFAR (D-127), achada em 2026-12-01.** Com o par `lr` ≈ 0,14 e 5 épocas, a perda de teste vira `NaN` em 59 de 60 simulações do CIFAR da `bsl`, 72 de 76 da `dsl`, 43 de 96 do CIFAR-100 da D-121 e nenhuma do CIFAR-10 da D-121, da `bcl` ou do MNIST. A clusterização não é afetada. Para trocar o par, a D-127 refaz o Monte Carlo de `lr`/épocas sem limite de memória, descartando os pares que divergem, e re-simula o CIFAR nas 4 condições com os mesmos `τ`, dados e máquinas (`projetos/algoritmos/logs/orquestracao-dir/memoria-lr/`, vigia no `cron`; resultado em `logs/resultados-cifar-lr-d127.json.gz`). Terminou em 2026-12-02 13:43, com a conferência sem erros: o CIFAR-100 ficou sem divergência (`lr` 0,01995, 5 épocas), mas o CIFAR-10 (`lr` 0,09091, 5 épocas) ainda divergiu em 17 de 20 simulações do `bsl` e 7 de 28 do `dsl`. A D-128 refaz só essas 24, com um novo Monte Carlo de 12 pares candidatos em 10 cenários (`projetos/algoritmos/logs/orquestracao-dir/memoria-lr2/`; resultado em `logs/resultados-cifar-lr-d128.json.gz`). Teste e rodada completa são encadeados no `cron` (`encadear.sh`), sem depender da sessão.

**Resultado da D-128 (concluída em 2026-12-04 15:00).** O Monte Carlo escolheu o par 35 (`lr` 0,05274, 5 épocas; 11 dos 12 pares sem divergência), e **nenhuma das 24 simulações refeitas divergiu**. A conferência deu 0 erros: a partição é igual à original rodada a rodada nas 144 execuções, e os hashes dos dados não mudaram. A acurácia média na rodada 50 das refeitas foi de 0,158 para 0,617 no `bsl` e de 0,230 para 0,578 no `dsl`. O notebook troca as 24 simulações pelas refeitas, então o `dsl` e o `bsl` do CIFAR-10 têm dois `lr` (0,05274 nas refeitas e 0,09091 nas outras). Com isso, a comparação mostra que, no CIFAR-10 em grupos, o `dcl` fica de 0,016 a 0,055 abaixo do `bsl` em acurácia, com a maior parte do custo vinda do limite de memória (D-129). A execução está descrita em [simulacao-d128.md](operacao/simulacao-d128.md).

### 4.12 Bugs e limitações conhecidos (StoCFL)

1. **Removido com o código (D-103).** Era: `StoCFL-FCC.py` e `StoCFL-FEMNIST.py` não importavam, porque pediam `femnist` de `settings.py` (corrigido em 2026-11-04). Os dois scripts e o `settings.py` foram apagados.
2. **Removido com o código (D-103).** Era: no `StoCFL-FCC.py`, o `--setting rotated` não funcionava (o `RotatedMNISTTrainer` lia `args.dataset`, `args.root` e outros argumentos que esse script não definia). O Rotated MNIST/CIFAR roda no pipeline unificado.
3. **Removido com o código (D-103).** Era: no `StoCFL-FCC.py`, o `--setting lskewed` com `--process 1` quebrava (o `LabelSkewMNISTTrainer` não tinha `.dataset`) e lia o MNIST de um caminho errado. Os grupos de classes de hoje são o `--label_groups 1` do pipeline.
4. **Removido com o código (D-103).** Era: o `StoCFL-FCC.py` só funcionava com `--train 0` (o `ShiftedMNISTTrainer` tinha o teste e o `evaluate` errados, e os outros trainers não tinham `evaluate`). A clusterização sem treino é o `--cenario stocfl --train 0`.
5. **Removido com o código (D-103).** Era: no `StoCFL-FEMNIST.py`, o "Global Model - Global Test" avaliava o modelo do servidor sem carregar o global antes. O FEMNIST e o adaptador LEAF foram apagados.
6. **Removido com o código (D-103).** Era: o `ShiftedMNISTTrainer._get_dataloader` fazia um `random_split` 80/20 a cada chamada, e o subconjunto de treino mudava toda vez.
7. **Assinatura do `SerialTrainer` (verificada, não é bug):** o `TreinadorClientes` chama `super().__init__(modelo, 0, cuda, logger)` de forma posicional. No `fedlab==1.2.1`, a versão fixada no `requirements.txt` da raiz, a assinatura é `SerialTrainer(model, client_num, cuda=False, logger=None)` (conferido no código-fonte em 2026-11-04). Então `cuda` e `logger` chegam aos parâmetros certos e o treinador usa a GPU.
8. **Corrigido em 2026-11-04.** Os centros de cluster usavam só os membros sorteados na rodada. Agora usam todos, como na Eq. 2 e na linha 9 do Alg. 1 do artigo (`centro_do_cluster` em [similaridade.py](../projetos/StoCFL/stocfl/similaridade.py#L33)). Nenhum cluster sorteado tem membro sem `psi` (invariante 5 de 4.5).
9. Sem divisão, as fusões são irreversíveis. A divisão no estilo do CFL de Sattler existe nos cenários `cfl` e `stocfl_cfl_tardio` (4.2), que testam a [hipótese da divisão](estudos/hipotese-stocfl-divisao-cfl.md), com os contrapontos e uma simulação sobre os `Ψ` guardados (D-057, D-058, D-097, D-098).
10. FedAvg sem ponderação por tamanho do dataset por padrão. É irrelevante na rotação, que tem clientes de tamanho igual, mas não com `--dirichlet_alpha`, em que os clientes de `n = 240` têm de 51 a 709 amostras, nem com `--label_groups`, em que os grupos de 3 classes do MNIST têm de 55% a 64% mais amostras que os de 2. **Mantido de propósito** na simulação do dropout com treino (D-045): é o que o código e o artigo fazem, e ponderar mudaria o algoritmo. Consequência: um cliente pequeno pesa tanto quanto um grande no `gmodel` e no modelo do cluster. **Desde 2026-11-27 há a opção `--fedavg_ponderado 1`** (D-120), que pondera pelo nº de imagens com que cada cliente treinou na rodada; ela é o padrão só com `--memoria_kib`, e sem ela os pesos continuam iguais e as execuções antigas idênticas bit a bit (4.11).
11. Custo: cada cliente sorteado treina **duas vezes** por rodada (cluster + global), mais a observação única. Os dados são lidos do disco só na primeira vez (o `TreinadorClientes` guarda os lotes em memória desde 2026-11-10, 4.6, D-049): a releitura do teste de 10.000 imagens a cada avaliação custava ~0,23 s por cluster avaliado e dominava a rodada quando há muitos clusters. O `psi.pkl` (~1,5 GB com 240 clientes, regravado a cada rodada) deixou de existir: o `-split.py` já não o gravava e o pipeline unificado também não (D-103). No servidor, os `Ψ`, os modelos e as agregações ficam na CPU, porque o `SerializationTool` do FedLab copia cada vetor para lá, e a `matriz_de_cossenos` calcula os cossenos entre centros par a par, num laço Python (~7.000 pares de vetores de 1,6 milhão de entradas com ~120 clusters). A alternativa `--gpu_server 1` existe no pipeline (4.9, D-066). Na avaliação, o `StoCFL-FCC+CFL.py` testa o `gmodel` uma vez para cada cluster avaliado, no mesmo conjunto de teste e com o mesmo modelo. O `StoCFL-FCC+CFL-split.py` fazia isso e ainda testava os modelos de cluster de novo no `evaluate_clients`. Desde 2026-11-17 (D-074), ele guarda as avaliações da rodada por (cluster, grupo) e por (global, grupo), testa o global uma vez por grupo, e o `evaluate_clients` só testa o que falta. Os resultados são idênticos e a rodada fica com cerca de um terço das passadas pelo teste (4.11).
12. **Modelo global encadeado (corrigido em 2026-11-04).** Nos cinco Trainers de então (hoje só há o `TreinadorClientes`), o segundo laço de `train` reatribuía `gmodel` a cada cliente, e cada cliente partia do resultado do anterior. Isso não é o FedAvg do artigo (4.15.3), em que todos partem de `ω_t`, então agora todos partem do mesmo `gmodel`. **Consequência importante:** isso afasta os resultados dos números publicados. Com MNIST real nos parâmetros da Tabela 1 (1200 clientes, 10%, 100 rodadas, 1 seed), o `gmodel` encadeado dava 95.00, contra 94.96 da linha FedAvg do artigo, e o FedAvg de verdade dá 78.04, próximo da linha FedProx (77.82). Isso sugere que as tabelas do artigo vieram do código encadeado; é uma inferência, não prova. Esta correção segue o texto do artigo por decisão do usuário (D-014).
13. **As três cópias de `StandaloneServer` foram unificadas (D-103).** Antes, o `StoCFL-FCC+CFL.py` tinha o dropout com retorno e o `-split.py` herdava dele, enquanto o `StoCFL-FCC.py` e o `StoCFL-FEMNIST.py` sorteavam `num_per_round` entre todos. Hoje há um `ServidorStoCFL` só, com `--drop` e `--drop_rounds` em qualquer cenário sem divisão. Com `--drop > 0`, quem tem ausências longas participa menos; com `--train 1`, isso muda quem contribui para o modelo global e para os modelos de cluster. O efeito foi medido (4.11): no ARI e no nº de clusters sem treino (D-037) e, com treino e rótulos Dirichlet, na acurácia (D-055).

### 4.13 Código legado ou não usado

Na D-103, o que nenhum dos três cenários usava foi apagado (o histórico do git guarda tudo): `fedscale/`, `leaf/`, `settings.py`, `config/` (partições `.pkl` antigas), `models/model.py`, `CNN_MNIST`, `AlexNet_CIFAR10`, `CNN_FEMNIST`, os trainers e as partições de FEMNIST, Shifted MNIST, label skew e Hybrid, e o MGDA e as funções de avaliação do `functional.py`. O projeto novo não tem código sem uso conhecido.

### 4.14 Dependências do FedLab usadas

| Símbolo | Uso no projeto |
|---|---|
| `SerializationTool.serialize_model / deserialize_model` | Modelo ↔ vetor 1-D de parâmetros. |
| `Aggregators.fedavg_aggregate(lista, pesos)` | Média de vetores, uniforme quando não há pesos e ponderada por `pesos / soma(pesos)` quando há; usada para o `gmodel` e os modelos de cluster (com os `m_i` de cada cliente sob `--fedavg_ponderado 1`, D-120). |
| `ModelMaintainer` | Base do `ServidorStoCFL` (`self._model`, `self.model_parameters`). |
| `SerialTrainer` | Base do `TreinadorClientes` (`self._model`, `self.cuda`, `self.gpu`, `self.model_parameters`, `self.client_num`). |
| `fedlab.utils.functional.evaluate(model, crit, loader)` | Retorna `(loss, acc)`; a loss é **somada** sobre os batches. O `avaliar_por_classe` faz a mesma conta e acrescenta o recall e a precisão por classe. |
| `random_slicing(dataset, num_clients)` | Partição IID: `dict cliente → índices`. |
| `Logger(nome, arquivo)` | Logging. |
| `hetero_dir_partition` | A partição Dirichlet (`particionar_dirichlet`). |

### 4.15 Fundamentos do artigo (por que o algoritmo funciona)

Fonte: versão publicada na *Neural Networks* 187 (2025) 107278, intitulada "StoCFL: A stochastically clustered federated learning framework for Non-IID data with dynamic client participation" (PDF `docs/artigos/StoCFL.pdf`). A versão original do arXiv (v1, março de 2023) se chamava "Stochastic Clustered Federated Learning"; as diferenças relevantes estão em 4.15.8. O artigo chama a etapa de agrupamento de **SFCC** (*stochastic federated client clustering*) e a de treino de **Bi-CFL**; os scripts do repositório usam "FCC". Quando a numeração de equações aparece, é a da versão publicada.

#### 4.15.1 Problema

- `N` clientes, cada um com um dataset local `D_i`. Existem `K` distribuições latentes `P_k`, e **o servidor não conhece `K`**.
- Quatro tipos de Non-IID (seguindo Hsieh et al.), com o cenário do artigo e o equivalente neste repositório:

| Tipo (artigo) | Cenário do artigo | Neste repo | Partição |
|---|---|---|---|
| *Feature distribution skew* (muda P(x)) | Rotated MNIST (0/90/180/270°) e Rotated CIFAR-10 (0/180°) | `--dataset mnist` ou `cifar` (rotação), com qualquer `--cenario` | `MNISTRotacionado`, `CIFAR10Rotacionado` |
| *Label distribution skew* (muda P(y)) | Pathological MNIST `{0,1,2},{3,4},{5,6},{7,8,9}`, 400 clientes | `--label_groups 1` (MNIST, CIFAR-10 e CIFAR-100; D-061, D-092, D-095), com `n` e `k` à escolha | `grupos_de_rotulos` |
| *Label concept skew* (muda P(y\|x)) | Shifted MNIST `y' = (y+s) % 10`, `s ∈ {0,3,6,9}` | **Removido na D-103** (`shifted` do `StoCFL-FCC.py`) | — |
| *Feature concept skew* (muda P(x\|y)) | Hybrid MNIST + FashionMNIST, 200 clientes | **Removido na D-103** (`fskewed` do `StoCFL-FCC.py`) | — |
| Real | FEMNIST (3.597 clientes) e FedCelebA (9.343 clientes) | **Removido na D-103** (`StoCFL-FEMNIST.py`, `leaf/`); FedCelebA nunca teve trainer | — |

- **Suposição 1 (CFL, citada de Sattler et al.):** existe uma partição `C = {c_1, …, c_K}` dos clientes, com `N ≥ K ≥ 2`, em que os clientes de cada `c_k` têm distribuições similares.
- O CFL convencional resolve, para cada cluster `k`, `min f_k(θ_k) = E[ℓ(θ_k; D^(k))]` (Eq. 1), treinando cada cluster **isoladamente**. O artigo aponta dois problemas:
  1. **Falta de flexibilidade do sistema.** Os métodos anteriores exigem todos os clientes presentes, ou conhecimento prévio do número de clusters.
  2. **Baixa eficiência de dados.** Sem troca de informação entre clusters, um cluster pequeno gera um modelo ruim.

#### 4.15.2 SFCC: clusterização estocástica

- **Extrator de distribuição:** `Ψ(D) = Normalize(∇_ψ ℓ(ψ; D))`, o **gradiente normalizado da perda no modelo âncora `ψ`**. O artigo o interpreta como a direção do modelo âncora até um mínimo local de `D`. A âncora **não é otimizada** durante o FL, e a loss é a mesma para todos os clientes (entropia cruzada).
- **Similaridade:** `cos(Ψ(D_i), Ψ(D_j)) = Ψ(D_i)·Ψ(D_j) / (‖Ψ(D_i)‖·‖Ψ(D_j)‖)`.
- **Por que dá para comparar clientes vistos em rodadas diferentes:** `ψ` e `ℓ` são fixos e compartilhados, então `Ψ(D_i)` é a mesma função de `D_i` em qualquer rodada. O algoritmo calcula `Ψ` só para clientes sorteados que ainda não participaram (Alg. 1, linha 5).
- **Evidência empírica** (Fig. 3): matrizes de cosseno entre clientes mostram que clientes com mais rótulos em comum, menor diferença de rotação, mesmo shift ou mesmo domínio têm cosseno maior. Não há prova formal.
- **Objetivo (Eq. 2):** `min_C Σ_{i<j} cos(Ψ(D̃_i), Ψ(D̃_j))`, onde `Ψ(D̃_j)` é a **média** de `Ψ(D_i)` sobre os clientes do cluster `j`, ou seja, clusters tão distantes entre si quanto possível. O limiar `τ` é a similaridade mínima para considerar dois datasets parecidos.
- **Algoritmo (Alg. 1, linhas 4–13):** cada cliente começa como um cluster, com `K̃ = N`. A cada rodada o servidor sorteia `m` clientes, calcula `Ψ` dos novos, atualiza a representação dos clusters, monta a matriz de cosseno `M` e **funde os pares com `M_ij > τ`**, reduzindo `K̃` em 1 por fusão. A minimização de Eq. 2 é gulosa; o artigo não prova que ela é atingida.
- **Caso limite:** se todos os clientes fossem sorteados na primeira rodada, o StoCFL vira clusterização aglomerativa clássica sobre a métrica do extrator.
- **Custo de comunicação:** uma comunicação adicional por cliente (baixar a âncora e subir o vetor `Ψ`), feita uma vez. Os métodos baseados em hipótese (IFCA) mandam vários modelos a cada rodada.
- **Âncora nos experimentos:** `ψ = ω_0`, o modelo global inicial. O artigo "argumenta" que `Ψ` é robusto à inicialização com base em 5 sementes, sem teste formal.

#### 4.15.3 Bi-CFL: treino bi-nível

Para cada cluster `k`:

```
min over θ_k:  h_k(θ_k; ω*) = f_k(θ_k) + (λ/2)·‖θ_k − ω*‖²          (Eq. 3)
s.t.  ω* ∈ argmin_ω G(f_1(ω), …, f_N(ω))
```

`G` é o objetivo global; **neste artigo `G` é o FedAvg**. O modelo global `ω*` é treinado com os dados de todos os clientes e funciona como regularizador, o que permite a transferência de conhecimento entre clusters. O treino é **alternado** (Alg. 1, linhas 14–23):

| Passo | Quem | O que |
|---|---|---|
| 1 | Servidor | Envia ao cliente `i` o modelo global `ω_t` e o modelo do cluster dele, `θ_k`. |
| 2 | Cliente | `θ_k^i ← θ_k − η·(∇f_i(θ_k) + λ·(θ_k − ω))`, ou seja, o modelo do cluster com termo proximal em direção a `ω`. |
| 3 | Cliente | `ω^i ← ω − η·∇f_i(ω)`: o modelo global com SGD puro, sem regularização. |
| 4 | Servidor | `ω_{t+1} ← FedAvg` dos `ω^i` de todos os sorteados; `θ_k ← FedAvg` dos `θ_k^i` dos sorteados do cluster `k`. |

O pseudocódigo mostra um passo de gradiente por modelo, mas o texto diz que os clientes executam "vários passos de SGD". Quando dois clusters se fundem, o texto diz apenas que "o servidor funde os modelos de cluster correspondentes", **sem especificar a regra**.

**Casos limites** (a base da interpretação de `τ` e `λ`):

| Configuração | Equivale a |
|---|---|
| `λ = 0` | CFL convencional (Eq. 1), clusters independentes |
| `λ` grande | Modelos de cluster ≈ modelo global. O artigo afirma que isso garante que os modelos de cluster "não serão piores que o global" (uma afirmação, não um teorema). |
| `τ = 1` | Nenhuma fusão: `K̃ = N`, equivale ao Ditto (FL personalizado) |
| `τ = −1` | Tudo em um cluster: equivale ao FedProx (FL global) |
| `λ = 0` e `τ = −1` | FedAvg (indicado na v1) |

#### 4.15.4 Inferência para clientes novos

Um cliente novo com dataset `D̂` envia `Ψ(D̂)`. O servidor:

1. calcula `d̂ = max_j cos(Ψ(D̂), Ψ(D̃_j))` e guarda o cluster `ĉ` que atinge o máximo;
2. se `d̂ ≥ τ`, atribui o cliente a `ĉ`; senão cria o cluster `K̃ + 1` com `θ_{K̃+1} = θ_ĉ`.

Mesmo sem cluster adequado, o cliente herda o modelo do cluster mais próximo como boa inicialização, e depois do treino o modelo mais próximo serve para predizer dados de clientes novos. Note a assimetria: a fusão usa `>` e a inferência usa `≥`. **Esta etapa não está implementada neste repositório.**

#### 4.15.5 Teoria

A versão publicada **não tem teoremas, lemas nem provas**. Só há a Suposição 1, citada de Sattler et al. Os resultados de convergência do CFL são atribuídos a Ghosh et al. e Ma et al. (2022). Também não há análise formal de complexidade ou de comunicação. As garantias do artigo são **empíricas**, em contraste com o Teorema da Separação do CFL (3.9.2).

#### 4.15.6 Experimentos do artigo

Todos usam 5 sementes (média ± desvio), PyTorch e FedLab.

| Experimento | Configuração | Resultado |
|---|---|---|
| Clusterização (seção 5.1) | MNIST patológico, rotacionado e shifted com 400 clientes cada (`K = 4`); Hybrid com 200 (`K = 2`). **50 rodadas, τ = 0.5, 10% por rodada**, âncora aleatória | Avaliado só por t-SNE de `Ψ` e pela curva do nº de clusters e do valor de Eq. 2 por rodada: o algoritmo "encontra o número correto de clusters sem conhecê-lo". **Sem ARI/NMI/pureza.** |
| Rotated MNIST/CIFAR (seção 5.2.1) | MNIST: `N ∈ {4800, 2400, 1200}` com `\|D\| ∈ {50, 100, 200}`, 100 rodadas, 5 épocas, **batch cheio**, lr 0.1. CIFAR: `N = 200`, `\|D\| = 500`, 200 rodadas, 5 épocas, **batch 50**, lr 0.1. **τ = 0.5, λ = 0.05**. Amostragem 10% e 100% | Tabela 1 abaixo |
| Shifted MNIST/CIFAR (5.2.2) | `N = 20`, `K = 4`, shifts `{0,3,6,9}`, todos participam, batch 128 e lr 0.1 para IFCA/FedSEM | Tabela 2 abaixo |
| FEMNIST e FedCelebA (5.2.3) | FEMNIST: 3.597 clientes; FedCelebA: 9.343 clientes, 200.288 imagens. **100 rodadas, 5% por rodada**, τ ∈ {0.55, 0.60}, dropout 0.5 | Tabela 3 abaixo. O StoCFL acha 2 clusters principais no FEMNIST (Fig. 8), coerente com Ghosh et al. e Marfoq et al. |
| Ablação de λ (5.3) | 50 rodadas, λ ∈ {0, 0.01, 0.05, 0.5, 1, 10} nos quatro cenários MNIST | Tabela 4 |
| Ablação de τ (5.3) | Rotated MNIST em 0° e 180° × 4 partições patológicas = 8 clusters, 400 clientes | Qualitativo (t-SNE, Fig. 9) |
| Clientes novos (5.4) | 30% dos clientes ficam de fora do FL e entram só na inferência | Tabela 5 |

Os baselines são FedAvg, FedInit, FedProx, Ditto (modelos global e personalizado), e IFCA, CFL e FedSEM (clusterizados), sob as mesmas condições Non-IID relatadas nos respectivos artigos. **Nenhum baseline está implementado neste repositório.**

**Tabela 1: acurácia de teste (%), recorte** (Rotated MNIST `K = 4`, Rotated CIFAR `K = 2`; nas colunas, taxa de amostragem 10% / 100%).

| Método | MNIST 4800×50 | MNIST 1200×200 | CIFAR 200×500 |
|---|---|---|---|
| FedAvg | 95.72 / 96.10 | 94.96 / 95.72 | 48.26 / 47.98 |
| FedInit | 96.29 / 97.04 | 96.03 / 96.65 | 48.09 / 48.79 |
| FedProx | 76.45 / 76.47 | 77.82 / 77.90 | 47.17 / 47.15 |
| Ditto | 65.05 / 73.60 | 79.38 / 83.96 | 46.91 / 46.61 |
| IFCA(4) | 91.74 / 90.43 | 91.00 / 88.69 | 50.80 / 51.40 |
| FedSEM(4) | 89.04 / 90.27 | 90.92 / 92.42 | 46.06 / 48.30 |
| **StoCFL** (τ = 0.5, λ = 0.05) | **97.00 / 97.36** | **96.71 / 97.40** | **52.84 / 54.99** |

O artigo também reporta MNIST 2400×100, IFCA(2)/(6) e FedSEM(2)/(6); o StoCFL fica sempre à frente, e a vantagem sobre o FedAvg no MNIST é de ~1 a 2 pontos. O artigo explica que o IFCA falha no MNIST porque um modelo pode "dominar" o outro desde o início: se ele se ajusta bem a duas distribuições nas primeiras rodadas, o outro nunca é atualizado. O FedSEM mostra o mesmo fenômeno, o que o artigo atribui à dependência da inicialização.

**Tabela 2: Shifted** (`N = 20`, todos participam).

| Método | Shifted MNIST (20 × 9600) | Shifted CIFAR-10 (20 × 8000) |
|---|---|---|
| FedAvg | 24.44 | 13.01 |
| FedInit | 25.13 | 13.53 |
| IFCA(4) | 98.11 | 54.05 |
| FedSEM(4) | 98.03 | 54.79 |
| CFL | **98.20** | 55.23 |
| StoCFL | 98.14 | **55.42** |

No Shifted MNIST o CFL é numericamente um pouco melhor; o artigo descreve o resultado como "desempenho de modelo próximo" e diz que a curva do StoCFL é melhor na maioria das rodadas, porque ele termina a clusterização cedo e o CFL só divide em estágios tardios, com participação total.

**Tabela 3: FEMNIST e FedCelebA** (100 rodadas, 5% por rodada).

| Método | FEMNIST | FedCelebA |
|---|---|---|
| FedAvg | 86.27 | 87.48 |
| CFL | 79.64 | 88.71 |
| IFCA(2) / IFCA(3) | 73.11 / 69.11 | 88.38 / 85.38 |
| FedSEM(2) / FedSEM(3) | 85.81 / 88.14 | 89.20 / 88.2 |
| StoCFL (τ = 0.55) | **90.92** | 91.12 |
| StoCFL (τ = 0.60) | 90.71 | **91.73** |

No FEMNIST, CFL e IFCA ficam **abaixo do FedAvg**, e o artigo atribui a vantagem do StoCFL ao uso dos dados de todos os clientes pelo modelo global. No FedCelebA, um τ pequeno produz 2 clusters principais e um τ maior produz 4; o desempenho é robusto à escolha.

**Tabela 4: efeito de λ** (acurácia %; "Global" é o `ω` final em todos os testes, as demais colunas são a média dos modelos de cluster).

| Cenário | Global | λ = 10 | 1 | 0.5 | 0.05 | 0.01 | 0 |
|---|---|---|---|---|---|---|---|
| Pathological | 92.17 | **89.28** | 86.89 | 83.49 | 37.83 | 24.12 | 24.05 |
| Rotated | 92.65 | 62.06 | 94.88 | 95.28 | **95.86** | 94.20 | 92.25 |
| Shifted | 24.46 | 32.69 | 92.36 | 93.85 | **95.12** | 93.80 | 92.22 |
| Hybrid | 92.50 | 92.26 | 92.75 | **92.77** | 92.69 | 91.99 | 90.11 |

Leitura: o melhor `λ` **depende do cenário** (o artigo conclui isso). Em Rotated e Shifted o melhor está em `λ = 0.05`, e o `λ = 0` (CFL puro) é pior, o que sustenta a ideia de que o regularizador transfere conhecimento. O contraste mais forte é o patológico, em que `λ ≤ 0.05` derruba a acurácia para 24–38% e `λ = 10` chega a 89%. Interpretação nossa, não do artigo: cada cluster vê só 2 ou 3 classes, então seu modelo precisa do conhecimento do global.

**Tabela 5: clientes novos** (acurácia %, 30% dos clientes só na inferência).

| Método | FEMNIST (participantes / novos) | FedCelebA (participantes / novos) |
|---|---|---|
| FedAvg | 85.93 / 86.70 | 88.79 / 89.65 |
| CFL | 79.78 / 73.24 | 89.38 / 85.73 |
| IFCA(2) | 74.82 / 75.78 | 89.82 / 88.29 |
| StoCFL | **91.00 / 91.06** | **90.79 / 91.46** |

O FedSEM não suporta inferência de clusters para clientes novos e ficou de fora. O CFL é quem mais perde acurácia nos clientes novos; segundo o artigo, FedAvg e IFCA ficam consistentes.

**Ablação de τ.** No cenário combinado (rotação 0°/180° × 4 partições patológicas), `τ > 0.76` agrupa apenas clientes parecidos **tanto em feature quanto em label** (clusters mais finos), enquanto `τ < 0.67` foca só na distribuição de rótulos e ignora a rotação. Em geral, **τ maior dá granularidade mais fina**. A relação exata entre τ e granularidade fica como trabalho futuro. A robustez a τ mostrada na Tabela 3 é atribuída ao modelo global.

**Estabilidade com a taxa de amostragem** (Tabela 1 e Fig. 6): o StoCFL varia pouco entre 10% e 100% (97.00 contra 97.36 no MNIST 4800×50). O IFCA exige a suposição prévia `M̃` do número de clusters e é sensível a ela.

#### 4.15.7 Orientação do artigo sobre hiperparâmetros

- **τ:** "determina o foco da clusterização"; maior τ dá clusters mais finos. Não há regra de escolha. Os valores usados foram 0.5 (Rotated/Shifted/Hybrid), 0.55 e 0.60 (FEMNIST/FedCelebA). Uma estratégia prática, nossa: rode com `--train 0` e olhe `cos_rec*.log` (4.9).
- **λ:** "o melhor λ depende do cenário Non-IID"; sugere ajustá-lo dinamicamente durante o treino (sem método) e consultar FedProx e Ditto para estratégias de escolha. Valor usado nas comparações com IFCA/FedSEM (Tabela 1): 0.05.
- **Âncora:** `ψ = ω_0`, aleatória.

#### 4.15.8 Limitações, trabalhos futuros e versões

Declarados pelos autores: combinar técnicas de transferência de conhecimento na otimização local, criar um mecanismo dinâmico de entrada e saída de clientes (dados locais que mudam, exclusão de clientes bizantinos de um cluster benigno) e estender o método para *prompt-tuning* federado.

Evidentes no texto (leitura nossa):

- Sem teoria; todas as garantias são empíricas.
- Fusões são irreversíveis, e um erro precoce não se corrige.
- `τ` e `λ` são escolhidos à mão.
- A qualidade da clusterização é avaliada visualmente, sem métricas como ARI/NMI.
- O pseudocódigo deixa em aberto a ordem dos pares, se `M` é recalculada após cada fusão e a regra de fusão de modelos. Também fica em aberto quais clusters entram em `M` e o que fazer com clientes nunca observados: a linha 8 percorre todos os clusters de `C`, inclusive os unitários de clientes ainda sem `Ψ`, enquanto o texto fala em fundir os clusters sorteados a cada rodada. O código segue o texto. Entre os clusters comparados, o centro não é ambíguo: a Eq. 2 usa todos os membros, e nenhum cluster sorteado tem membro sem `Ψ` (4.5, invariante 5).
- O pseudocódigo usa um passo de gradiente, o texto diz "vários passos".

Diferenças entre a v1 (arXiv, 2023) e a publicada: a publicada acrescenta os baselines FedInit e FedSEM, o dataset FedCelebA, a informação explícita de que `G` é o FedAvg e a seção de clientes novos em dois datasets; a Tabela 3 passou a listar só τ = 0.55 e 0.60 (a v1 listava também 0.65). O restante do método é o mesmo. As afirmações sobre a v1 vêm de leitura de segunda mão da versão HTML do arXiv; a publicada foi lida diretamente do PDF.

### 4.16 Mapa artigo ↔ código

#### Nomes

| Artigo | Código |
|---|---|
| SFCC (clusterização estocástica) | fase de clusterização de `ServidorStoCFL.executar` + `agrupar_por_cluster` + `fundir_clusters` + `unir` |
| Bi-CFL | `ServidorStoCFL._treinar_rodada` (`--train 1`) |
| `Ψ(D_i)` | `self.psi[cid]` |
| Âncora `ψ` | `self.ancora` |
| Modelo global `ω` | `self.modelo_global` |
| Modelo de cluster `θ_k` | `self.modelo_do_cluster[k]` |
| Matriz `M` | `matriz_de_cossenos` + `ordenar_pares` (`M_ij = cosseno`) |
| `τ`, `λ`, `η`, `m`, `T` | `args.tau`, `args.mu`, `args.lr`, `args.num_per_round`, `args.com_round` |
| Conjunto `P` de clientes já observados | `self.psi.keys()` |
| `K̃` | número de entradas não vazias de `membros_do_cluster` |
| Clientes que saem e voltam (dropout com retorno) | O artigo não trata. É uma extensão deste repositório: `Disponibilidade` (4.8) e o sorteio entre os disponíveis (`--drop`). A ideia vem do MimiC (Sun, Mao e Zhang, *IEEE TMC*, 2024), cuja Suposição 1 (`τ(t,i) ≤ τ_max`) limita a ausência; o processo daqui foi escrito do zero, sem copiar o código do MimiC ([plano](planos/plano-dropout-stocfl.md), D-031 e D-032). |

#### Onde o código segue ou diverge do artigo

| Elemento | Artigo | Código | Consequência |
|---|---|---|---|
| **Representação `Ψ`** | `Normalize(∇ℓ(ψ; D))`: **um gradiente** no modelo âncora, sem treino | `calcular_psi` ([treino.py:14](../projetos/StoCFL/stocfl/treino.py#L14)) | **Segue o artigo.** O código original usava `ψ_i = anchor − θ` depois de `obep` épocas de SGD, sem normalizar: em MNIST real, cosseno com `∇ℓ` de 0.96 com `obep=10` e de 0.50 com `obep=20`, lote 50. A partição final em Rotated MNIST foi a mesma. |
| Centro do cluster | Eq. 2: média de `Ψ` sobre **todos os membros** do cluster (o Alg. 1, linha 9, escreve soma, o que dá o mesmo cosseno) | `centro_do_cluster`: média dos `ψ` de todos os membros | **Segue o artigo.** O código original usava só os membros sorteados na rodada. Em Rotated MNIST real, a partição foi idêntica nas duas formas (2 seeds), porque as rotações se separam com folga (fim da seção 8). |
| Limiar | Fusão com `M_ij > τ` | `cossenos[par] > self.tau` em `fundir_clusters` | **Segue o artigo.** |
| Ordem e regra das fusões | Não especificada | Pares em ordem decrescente de cosseno; para no primeiro que não passa de `τ`. A matriz é calculada **uma vez** por rodada. | Equivale a *single linkage* com corte em `τ`, com transitividade: `A~B` e `B~C` juntam `A,B,C` mesmo com `cos(A,C) < τ`. |
| Fusão de modelos | "O servidor funde os modelos" (sem regra) | `unir`: se `\|C_i\| < \|C_j\|` e `j` tem modelo, `i` herda o de `j`; senão `i` mantém o seu (pode não ter nenhum, e então volta a `ω₀`). `i` é o menor id. | O modelo do cluster maior tende a vencer, mas não sempre: se `j` não tem modelo ainda, `i` mantém o seu mesmo sendo menor. |
| Passos locais | Alg. 1: um passo; texto: vários | `args.epochs` épocas completas | Mais deriva do cliente com `epochs` alto. |
| Termo proximal | `λ·(θ − ω)` no gradiente | `loss = CE + 0.5·mu·Σ‖w − w0‖²` com `w0 = modelo_global` do início da rodada (`_treinar_com_termo_proximal`) | Idêntico, com `mu = λ`. |
| Modelo global `G` | FedAvg: todos partem de `ω_t`, e o servidor faz a média | `_treinar_sozinho` a partir do mesmo `modelo_global` para cada cliente + `fedavg_aggregate`, média uniforme | **Segue o texto do artigo**, mas não as tabelas: o código encadeado original é o que chega perto dos números publicados (4.12 #12). |
| Agregação | `FedAvg` | `Aggregators.fedavg_aggregate` sem pesos por tamanho; com `--fedavg_ponderado 1` (padrão com `--memoria_kib`), ponderado pelo nº de imagens de cada cliente na rodada | Sem pesos, é irrelevante só na rotação (clientes de tamanho igual); no Dirichlet e no `--label_groups` os tamanhos variam (4.12 #10). |
| Cliente novo | Seções 4 e 5.4: regra do cosseno com `τ` | **Não implementado** | Tabela 5 não é reproduzível. Está no [backlog](backlog.md). |
| Indisponibilidade de clientes | Participação parcial por sorteio uniforme de `m` clientes por rodada. Um "mecanismo dinâmico de entrada e saída de clientes" é trabalho futuro declarado (4.15.8). | **Extensão opcional** do pipeline: `--drop` e `--drop_rounds`. Quem está fora não é sorteado, e `m` é completado só entre os disponíveis. Com `--drop 0` (padrão), o código se comporta como o do artigo. | Nenhum resultado do artigo usa isso. O efeito esperado é um atraso curto na observação dos clientes, e o efeito no ARI não foi medido (4.1, 4.9). |
| Baselines | FedAvg, FedInit, FedProx, Ditto, IFCA, CFL, FedSEM | **Nenhum implementado** (o `modelo_global` é o FedAvg dos clientes sorteados, com o mesmo treino local) | Tabelas 1–3 não são reproduzíveis só com este repo. |
| Métrica | Acurácia média dos modelos de cluster nos testes dos respectivos clusters, e do modelo global em todos os testes | Cada cluster sorteado é testado no grupo do **primeiro membro**; resultado em `accuracy.pkl`, com o recall por classe ao lado (`avaliar_com_recall`, extensão deste repositório) | Sem agregação por sementes e sem ARI/NMI. Com `--dirichlet_alpha` só há um teste (balanceado), que penaliza o modelo de um cluster especializado; o recall por classe permite ponderar pela distribuição de rótulos do cluster. |
| Dados non-IID nos rótulos | O artigo usa rotação, shift e skew patológico de rótulos (grupos de classes) | **Extensão opcional:** `--dirichlet_alpha` (Dirichlet nos rótulos, sem rotação, `k = 1`) | Nenhum resultado do artigo usa isso. Sem grupos reais, não há ARI contra um gabarito. |
| Modelo CIFAR | "Duas camadas conv + duas FC", sem informar os tamanhos | `CNNCifar10`: duas conv + duas FC (120→10) | **Segue o artigo.** O código original tinha três FC (120→84→10). O tamanho 120 é uma escolha (D-016). |
| Modelo FEMNIST | Duas conv, max pooling, duas FC, inicialização Xavier e dropout 0.5 **entre as camadas convolucionais e as FC** | **Removido na D-103** (`CNN_FEMNIST` e o FEMNIST) | O código original tinha dropout 0.25 após a convolução e 0.5 entre as duas FC; a versão corrigida a seguir o artigo ficou no histórico do git. |
| Inicialização dos modelos de cluster | `ω₀ = θ₁ = ⋯ = θ_N`: todos os modelos de cluster começam em `ω₀` | `modelo_do_cluster` começa vazio, e um cluster sem modelo recebe `deepcopy(self.ancora)` na primeira vez que um membro é sorteado (`ServidorStoCFL._treinar_rodada`, [servidor.py:159](../projetos/StoCFL/stocfl/servidor.py#L159)) | **Segue o artigo**, com a cópia feita sob demanda. O código original usava o `gmodel` atual. O efeito foi desprezível em Rotated MNIST real (até 0.0001). |
| Objetivo da Eq. 2 (Fig. 5) | Curva do nº de clusters e do valor da Eq. 2 por rodada | O código não calcula a Eq. 2. O nº de clusters sai de `cluster.pkl` | A Fig. 5 não é reproduzível só com os logs existentes. |
| Sementes | 5 sementes | O `StoCFL-FCC+CFL.py` antigo trazia num comentário `[0, 42, 1998, 4421380, 789190]` (o pipeline não repete o comentário) | Provável conjunto usado nos experimentos. |

### 4.17 Reproduzindo os experimentos do artigo com este repositório

**Desde a D-014, o código segue o texto do artigo, e os resultados de treino ficam abaixo das tabelas publicadas** (seção 8), que parecem ter vindo do código original (4.12 #12). A clusterização continua correta. Para chegar perto das tabelas, use o código original, até o commit `3159d55`. **Na D-103, os experimentos que dependiam do `StoCFL-FCC.py` e do `StoCFL-FEMNIST.py` (Shifted, Hybrid, FEMNIST) deixaram de ser reproduzíveis neste repositório**; as linhas abaixo que citam esses scripts valem para o histórico do git, anterior à D-103.

Os parâmetros abaixo são os do artigo; os comandos são **aproximados**, porque o artigo não informa vários hiperparâmetros do FEMNIST.

| Experimento | Parâmetros do artigo | Comando aproximado | Cuidados |
|---|---|---|---|
| Rotated MNIST (Tab. 1) | `N ∈ {4800, 2400, 1200}`, 100 rodadas, 5 épocas, batch cheio, lr 0.1, τ 0.5, λ 0.05, 10% ou 100% | `python pipelines/executar_pipeline.py --cenario stocfl --n 4800 --com_round 100 --num_per_round 480 --lr 0.1 --epochs 5 --mu 0.05 --tau 0.5 --seed 0 --dataset mnist --process 1` | **Omita `--batch_size`** (= `None` = batch cheio). Memória: `psi` guarda um vetor de ~1,63 M parâmetros (6,5 MB) por cliente, então 4800 clientes ocupam **~31 GB** em memória (o pipeline não grava mais o `psi.pkl`, que somava isso em disco a cada rodada). Para `N = 1200`, ~7,8 GB. `--process 1` gera `N` arquivos `.pkl`. |
| Rotated CIFAR (Tab. 1) | `N = 200`, 200 rodadas, 5 épocas, batch 50, lr 0.1, τ 0.5, λ 0.05 | `python pipelines/executar_pipeline.py --cenario stocfl --n 200 --com_round 200 --num_per_round 20 --batch_size 50 --lr 0.1 --epochs 5 --mu 0.05 --tau 0.5 --seed 0 --dataset cifar --process 1` | Use `--num_per_round 200` para 100% de amostragem. |
| Qualidade da clusterização (5.1) | 400 clientes (Hybrid: 200), 50 rodadas, τ 0.5, 10% por rodada, `--train 0` | Só o label skew: `python pipelines/executar_pipeline.py --cenario stocfl --dataset mnist --label_groups 1 --k 4 --n 400 --com_round 50 --num_per_round 40 --tau 0.5 --train 0 --seed 0 --process 1` | Shifted e Hybrid foram removidos na D-103. O artigo avalia por t-SNE e curva de nº de clusters; o repo só grava `cluster.pkl` e `cluster_rec.log`, sem t-SNE nem ARI/NMI (os notebooks calculam o ARI contra o gabarito). |
| Shifted `N = 20` (Tab. 2) | 20 clientes, todos participam | **Removido na D-103** (o `ShiftedMNISTTrainer`, com 400 clientes fixos, e o particionador de Shifted) | Nunca foi reproduzível sem editar o código; falta também o particionador de Shifted CIFAR. |
| FEMNIST (Tab. 3) | 3.597 clientes, 100 rodadas, 5% por rodada, τ 0.55 ou 0.60 | **Removido na D-103** (`StoCFL-FEMNIST.py`, `leaf/`) | O artigo não informa lr, épocas, batch nem λ do FEMNIST. O código está no histórico do git. |
| Ablação de λ (Tab. 4) | 50 rodadas, λ ∈ {0, 0.01, 0.05, 0.5, 1, 10} | `--mu <λ> --train 1` | Use Rotated MNIST/CIFAR (`--dataset mnist` ou `cifar`) com `--cenario stocfl`. |
| Clientes novos (Tab. 5), FedCelebA | — | **Não implementado** | Sem trainer de CelebA e sem inferência de clientes novos. |

Para as 5 sementes, faça uma execução por valor de `--seed` (0, 42, 1998, 4421380 e 789190, do comentário do código). Como `--seed` entra no nome do diretório de dados (`rotated_{dataset}_{n}_{seed}`), cada semente exige `--process 1` e gera uma nova partição.

---

## 5. CFL × StoCFL: comparação

| Aspecto | CFL | StoCFL |
|---|---|---|
| Direção | **Divisivo**: 1 cluster que se bipartiu | **Aglomerativo**: N clusters que se fundem |
| Sinal de similaridade | `ΔW` da rodada atual, a partir do modelo do cluster (muda a cada rodada) | `Ψ`, o gradiente normalizado calculado **uma vez** em uma âncora fixa |
| Participação | Assume **todos** os clientes em toda rodada | **Parcial** (`num_per_round`); ψ de rodadas diferentes são comparáveis. Opcionalmente com clientes indisponíveis por algumas rodadas (`--drop`, 4.1) |
| Quando agrupa | Só depois que o FL converge (`mean_norm < EPS_1`, `max_norm > EPS_2`, `γ_max`) | Desde a 1ª rodada (independe do treino; dá para rodar com `--train 0`) |
| Nº de clusters controlado por | `EPS_1`, `EPS_2` (normas absolutas, sensíveis a lr etc.) | `τ` (cosseno, invariante à escala) |
| Algoritmo de agrupamento | Bipartição que minimiza a maior similaridade entre os lados (Alg. 1 do artigo, ≡ *single linkage* até restarem 2) | *Single linkage* com limiar τ entre os clusters amostrados |
| Erros | Divisões irreversíveis | Fusões irreversíveis |
| Modelos | 1 por cluster + cache dos modelos ancestrais | 1 por cluster **+ 1 global**, com termo proximal μ (bi-nível) |
| Escolha final do modelo | O cliente escolhe o melhor modelo do cache | Modelo do seu cluster |
| Código | Notebook + PyTorch puro | Pacote `stocfl` + pipeline CLI, com FedLab 1.2.1 (que roda também o CFL, no cenário `cfl`) |
| Garantias teóricas | **Teorema da Separação**: sob hipóteses sobre o ruído do gradiente (`γ`), a bipartição por cosseno é correta; o notebook verifica a condição de `γ_max` | **Nenhuma**: só evidência empírica (t-SNE, curvas, tabelas) |
| Regra de escolha dos limiares | `ε1 ≈ max‖Δθ_c‖/10`, `ε2 ∈ [ε1, 10·ε1]` | Nenhuma para `τ` e `λ`; só ablações |
| Clientes novos | Árvore de parâmetros (Alg. 4); **não implementada** no notebook | Regra do cosseno com `τ` (4.15.4); **não implementada** nos scripts |
| Baselines nos experimentos | Só o FL | FedAvg, FedInit, FedProx, Ditto, IFCA, CFL, FedSEM (nenhum implementado no repo) |
| Setup dos experimentos | 20 clientes, label-swap/permutação, 3 épocas, batch 100; AG News | 200 a 4800 clientes (rotação), 400 (shift, label skew), 200 (hybrid), FEMNIST; amostragem parcial |

---

## 6. Orientações para agentes de IA e mantenedores

**Antes de mudar algo:**
- O servidor é um só (`ServidorStoCFL`, com a `DivisaoCFL`) e há um só treinador (`TreinadorClientes`), então uma mudança de algoritmo vale para os três cenários (4.2). Depois de mexer, confira que os resultados não mudaram: rode os cenários com a mesma seed antes e depois e compare os `.pkl` bit a bit, como na verificação da D-103 (4.11).
- No CFL, os pesos (`client.W`) são **referências vivas** aos `Parameter`s do modelo, e `copy()` altera o modelo in-place.
- No StoCFL, modelos são vetores 1-D. Use `SerializationTool` para ir e voltar de `nn.Module`.
- Preserve os invariantes de 4.5, especialmente "id do cluster = menor id de cliente membro".

**Onde mexer para...**

| Objetivo | Onde |
|---|---|
| Trocar a métrica de similaridade (StoCFL) | `cosseno` e `matriz_de_cossenos` ([similaridade.py:5](../projetos/StoCFL/stocfl/similaridade.py#L5)); com `--gpu_server 1`, `matriz_de_cossenos_em_bloco`. |
| Trocar a métrica de similaridade (CFL) | `pairwise_angles` ([fl_devices.py:61](../projetos/clustered-federated-learning/fl_devices.py#L61)). |
| Mudar o critério de divisão do CFL | Condição `if mean_norm<EPS_1 and ...` na célula 9 do notebook. |
| Mudar a regra de fusão (ex.: average linkage, recalcular similaridade após cada fusão) | `fundir_clusters` + `unir` ([servidor.py:220](../projetos/StoCFL/stocfl/servidor.py#L220)). O efeito de *complete linkage*, de *average linkage* e de recalcular o centro depois de cada fusão foi simulado sobre os `Ψ` guardados, sem treino, na [hipótese da divisão](estudos/hipotese-stocfl-divisao-cfl.md), seção 6.3. |
| Mudar herança de modelo na fusão (ex.: média ponderada) | `unir`, o trecho que herda o modelo do cluster maior. |
| Mudar a lei de indisponibilidade dos clientes (ex.: queda por grupo de rotação) | `Disponibilidade` ([disponibilidade.py:4](../projetos/StoCFL/stocfl/disponibilidade.py#L4)), com os testes em `tests/test_disponibilidade.py`. O sorteio entre os disponíveis fica em `ServidorStoCFL._sortear_clientes` ([servidor.py:133](../projetos/StoCFL/stocfl/servidor.py#L133)). |
| Desligar o acoplamento com o global | `--mu 0`. |
| Novo cenário de dados (StoCFL) | Criar uma classe que herda `ParticionadorBase` (`gerar_particoes`) em `dados/` e ligá-la em `gerar_particoes` (`dados/__init__.py`); o `TreinadorClientes` lê qualquer partição no formato `train/data<cid>.pkl` e `test/data<grupo>.pkl`. Um modelo novo entra em `modelos/` e em `MODELO_POR_DATASET`. |
| Novo cenário no CFL | Célula 5 (transformações por cliente) e/ou `split_noniid`. |
| Medir a qualidade da clusterização | Comparar `cluster.pkl` / `exp_*_logs.pkl` com o ground truth de 4.6 (ex.: ARI/NMI do sklearn); hoje isso não é calculado. |
| Implementar clientes novos no StoCFL | Calcular o `ψ` do cliente novo, comparar com os centros e aplicar a regra `≥ τ` ou criar cluster (4.15.4). |

**Checklist para rodar o StoCFL sem surpresas:** passar `--n --com_round --num_per_round --seed` (sem default; `--batch_size` e `--obbs` podem ser omitidos e valem batch cheio); usar `--process 1` só na primeira vez.

**Checklist para o CFL:** manter `frac=1.0`.

---

## 7. Glossário

| Termo | Significado |
|---|---|
| Rodada (*communication round*) | Ciclo servidor → clientes treinam → servidor agrega. |
| `ΔW` / `dW` | Atualização de pesos de um cliente em uma rodada (CFL). |
| Âncora (`ancora`) | Modelo inicial fixo em que o StoCFL calcula o gradiente de cada cliente. |
| ψ (`psi`) | No código, `psi[cid]` é a representação de um cliente, o `Ψ(D_i)` do artigo. No artigo, `ψ` (sem índice) é a **âncora**, e no código ela se chama `ancora`. |
| τ (`tau`) | Limiar de similaridade de cosseno para fusão (StoCFL). |
| μ (`mu`, λ no artigo) | Peso do termo proximal entre o modelo do cluster e o global. |
| `EPS_1`, `EPS_2` | Limiares de norma do critério de divisão do CFL. |
| FCC / SFCC | *(Stochastic) Federated Client Clustering*: só a etapa de agrupamento do StoCFL. O artigo publicado usa SFCC; os scripts, FCC. |
| Bi-nível | Otimização simultânea de modelos de cluster e de um modelo global acoplados por μ. |
| Ground truth de cluster | Grupo "real" de um cliente nos cenários sintéticos (rotação, shift, domínio). |
| Shard | Pedaço IID de um dataset atribuído a um cliente (`random_slicing`). |
| Dropout com retorno / disponibilidade | Opção `--drop` do pipeline: um cliente cai, fica fora até `--drop_rounds` rodadas, não é sorteado enquanto estiver fora e volta depois. Não confundir com o *dropout* das camadas de uma rede neural, nem com `--tau`, o limiar de cosseno. |
| Bi-CFL | Etapa de treino do StoCFL: modelo de cluster com termo proximal para o modelo global (Eq. 3). |
| `G` | Objetivo global do StoCFL; no artigo é o FedAvg. |
| Clientes congruentes / incongruentes | Congruentes: existe um único modelo bom para todos (Suposição 1 do CFL). Incongruentes: não existe, e vale a pena separá-los. |
| `γ_i`, `γ_max` | Erro relativo do gradiente empírico do cliente `i` em relação ao verdadeiro, `‖∇R−∇r_i‖/‖∇R‖`, e seu máximo. É um limite assumido, não medido. |
| `α_intra^min`, `α_cross^max` | Menor cosseno entre clientes da mesma distribuição e maior cosseno entre clientes de lados opostos de uma bipartição. |
| Gap de separação `g(α)` | `α_intra^min − α_cross^max`; se for maior que 0, a bipartição por cosseno é correta. Só pode ser calculado conhecendo os clusters reais. |
| Árvore de parâmetros | Estrutura do CFL que guarda o modelo e o cluster de cada divisão, usada para atribuir clientes novos. |
| Single / complete linkage | Em agrupamento aglomerativo, a distância entre clusters é a do par mais próximo (*single*) ou a do par mais distante (*complete*). |

---

## 8. Referências e versões dos artigos

| Artigo | Versão usada | Observações |
|---|---|---|
| Sattler, Müller, Samek. *Clustered Federated Learning: Model-Agnostic Distributed Multitask Optimization Under Privacy Constraints*. IEEE TNNLS 32(8):3710–3722, 2021. DOI 10.1109/TNNLS.2020.3015958. arXiv:1910.01991 | PDF local (versão TNNLS, 13 páginas) | A versão TNNLS inclui a **recomendação de `ε1` e `ε2`** (3.9.8), que o texto do arXiv v1 não tem. A numeração de equações citada neste guia é a da TNNLS. |
| Zeng, Hu, Liu, Yu, Wang, Xu. *StoCFL: A stochastically clustered federated learning framework for Non-IID data with dynamic client participation*. Neural Networks 187 (2025) 107278. DOI 10.1016/j.neunet.2025.107278. arXiv:2303.00897 | PDF local `StoCFL.pdf` (versão publicada, 12 páginas); código oficial indicado em nota de rodapé do artigo | A v1 do arXiv (2023) se chamava *Stochastic Clustered Federated Learning*. As diferenças estão em 4.15.8; o que este guia afirma sobre a v1 vem de leitura de segunda mão da versão HTML do arXiv. |

Como as fórmulas foram verificadas: o texto dos PDFs foi extraído com `pdftotext`. Onde os símbolos gregos saíram truncados (por exemplo, no Teorema 1), as expressões foram conferidas com a versão HTML do arXiv. As tabelas de resultados foram copiadas do PDF publicado do StoCFL (recorte na Tabela 1).

O que **não** foi verificado: treino real do StoCFL em label skew, shifted, hybrid, CIFAR e FEMNIST (este último só rodou com dados falsos), e os experimentos do artigo do CFL (label swap, CIFAR, AG News).

**Verificação com dados sintéticos (2026-11-04).** Os trechos abaixo são o código real do repositório, extraído por AST e executado em ambientes temporários fora do repositório. Eles mostram a correção lógica, e não o desempenho. Os scripts não foram versionados (D-013 em [decisoes.md](decisoes.md)).

| O que | Como | Resultado |
|---|---|---|
| CFL: bug de índices na 2ª divisão (3.7 #1) | `Server.cluster_clients` real, 10 clientes em 3 grupos, scikit-learn 1.3.2 | Confirmado: com `[c1, c2]` faltam clientes e há duplicados; com `idc[c1], idc[c2]` sai correto. |
| CFL: `affinity` (3.7 #4) | A mesma chamada em scikit-learn 1.3.2 e 1.9.1 | `FutureWarning` no 1.3.2; `TypeError` no 1.9.1. |
| CFL: *complete* × Alg. 1 (3.10) | 3000 matrizes de cosseno (grupos compactos e alongados, 2 a 5 clientes por grupo, ruído variável), comparadas com o Alg. 1 transcrito do artigo e com a força bruta da Eq. 33 | Com `g(α) > 0` (1609 casos): 0 divergências. Com `g(α) ≤ 0` (1391): 729 divergências, e em todas o *complete* fica pior que o ótimo da Eq. 33. O Alg. 1 achou o ótimo em todos os casos. |
| StoCFL: fusão por limiar (4.1, 4.16) | `unite`, `bucket` e `inter_cluster_union` reais, com `cosine_sim` e `fedavg_aggregate` em Python puro; 5 seeds × 40 rodadas | O resultado de cada rodada é exatamente o das componentes conexas do grafo `cos ≥ τ` entre os centros dos clusters sorteados (*single linkage* com corte em τ). Invariante 1 de 4.5 mantida. **Nota (2026-11-20, D-092):** isso vale para os centros, rodada a rodada, e não para o grafo entre os `Ψ` dos clientes ao longo das rodadas. Nas 26 execuções `nosplit` do CIFAR-100 Dirichlet (D-072, D-083), a partição da rodada 1 é igual às componentes conexas do grafo cos(`Ψ`) ≥ τ entre clientes, mas da rodada 2 em diante a fusão por centros junta mais (de 1 a 7 clusters a menos em 14 delas), o efeito da hipótese 3.3. Uma varredura de τ precisa rodar o StoCFL, e não só as componentes conexas dos cossenos gravados. |
| StoCFL: invariante 5 de 4.5 | A mesma simulação | Nenhum cluster sorteado, nem cluster com mais de um membro, teve cliente sem `psi`. |
| FedLab 1.2.1 | Leitura do código-fonte baixado com `pip download`, sem instalar nem executar | `SerialTrainer(model, client_num, cuda, logger)` (4.12 #7). `fedavg_aggregate` é média uniforme com `weights=None`. `evaluate` devolve a loss **somada** sobre os batches e a acurácia média. `random_slicing` gera partes IID de tamanho igual. |

**Treino real, código original (2026-11-04).** Python 3.12, torch 2.15 em CPU, scikit-learn 1.3.2 e FedLab 1.2.1, com EMNIST e MNIST reais. O CFL rodou com as células do próprio notebook, e o StoCFL com as classes reais extraídas por AST. Só foram trocados a GPU, a gravação em disco e o gráfico. Cada variante mudou um único ponto no código. Estes resultados descrevem o código **antes** das correções de D-014.

| O que | Configuração | Resultado |
|---|---|---|
| CFL: notebook como está | 12 seeds, parâmetros do notebook | A seed 42 divide na rodada 33 (a figura salva mostra ~32), com os grupos corretos e acurácia de 0.62 para 0.74. A 1ª divisão saiu correta em 12 de 12. 7 seeds fizeram divisões extras, e 4 terminaram com partição inválida (3.7 #1). |
| CFL: correção de índices | As 4 seeds inválidas | Acurácia final de 0.718, 0.708, 0.631 e 0.612 para 0.757, 0.718, 0.720 e 0.728. |
| CFL: `γ_max = 0.75` (com os índices corrigidos) | 7 seeds com divisão extra; valor escolhido depois de ver os dados | 6 de 7 ficaram só com os 2 grupos; acurácia parecida. |
| CFL: outras variantes | 3 seeds por variante | Sem decaimento do lr: 1ª divisão na rodada 53, na 80 ou nunca, contra 28 a 34 com ele. Buffers de momentum zerados: acurácia final de 0.737–0.742, contra 0.734–0.738. SGD puro com os limiares antigos: só 1 de 3 seeds dividiu. Sem o aquecimento de 20 rodadas: resultado idêntico. *Single* × *complete*: coincidem na 1ª divisão. |
| StoCFL: operações do treino | MNIST real, 40 clientes | `train` real: cada cliente parte do resultado do anterior. `train_alone_prox` bate com a linha 21 do Alg. 1 (erro de 7e-9). Com `obep=1` e batch cheio, `ψ = η∇ℓ`. |
| StoCFL: variantes, cenário da seção 5.1 | 400 clientes, 10%, 50 rodadas, τ=0.5, λ=0.05, 2 a 3 seeds | Código: global ~0.91, cluster ~0.94, ARI 1.0. Com FedAvg de verdade: global ~0.68, cluster ~0.90. Centro com todos os membros, `Ψ` do artigo e `θ` em `ω₀` não mudaram a partição nem a acurácia além de 0.0001. A Tabela 4 do artigo traz 92.65 e 95.86. |
| StoCFL: Tabela 1 | 1200 clientes, `\|D\| = 200`, 10%, 100 rodadas, 1 seed | StoCFL 96.65 (artigo: 96.71). `gmodel` encadeado 95.00 (FedAvg no artigo: 94.96). FedAvg de verdade 78.04 e um único cluster com termo proximal sem encadear 77.98 (FedProx no artigo: 77.82). O artigo não informa o μ do FedProx. |

**Depois das correções de D-014 (2026-11-04).** Mesmo ambiente, com scikit-learn 1.9. A clusterização e o notebook rodaram com os scripts e as células reais. O treino do StoCFL usou as classes reais extraídas por AST, sem GPU e sem gravar em disco.

| O que | Configuração | Resultado |
|---|---|---|
| CFL: notebook inteiro | Todas as células, seed 42 | Roda sem erro. Uma divisão, com os grupos `[0–4]` e `[5–9]`. |
| CFL: limiares | `ε1 = 0.2`, `ε2 = 0.8`, SGD puro, Alg. 1, 80 rodadas, 13 seeds | Todas dividem, a 1ª divisão sempre acerta e nenhum cluster mistura grupos. 11 terminam exatamente nos 2 grupos, e 2 têm uma divisão extra dentro de um grupo. Acurácia final de 0.64 a 0.73. Sem divisão, o FL fica em ~0.60. Testado com `γ_max = 0`; o valor 0.5 não rejeitaria nenhuma dessas tentativas, porque todos os limites ficaram acima de 0.71. |
| StoCFL: clusterização da seção 5.1 | Scripts reais, 50 rodadas, 10% por rodada, τ = 0.5 | Rotated, Shifted e Pathological (400 clientes): 4 clusters e 1 cliente ainda não sorteado. Hybrid (200 clientes): 2 clusters e 2 clientes ainda não sorteados. ARI 1.0 em todos, nos clusters com mais de um membro. Confirma a afirmação do artigo de que o algoritmo encontra o número correto de clusters. |
| StoCFL: treino, cenário da seção 5.1 | Rotated MNIST, 400 clientes, 10%, 50 rodadas, λ = 0.05, 3 seeds | Global ~0.68 e cluster ~0.90, contra 92.65 e 95.86 na Tabela 4 do artigo. |
| StoCFL: treino, Tabela 1 | Rotated MNIST, 1200 clientes, 10%, 100 rodadas, λ = 0.05, 1 seed | Global 78.04 e cluster 90.99, contra 94.96 (FedAvg) e 96.71 (StoCFL) no artigo. Antes das correções, eram 95.00 e 96.65. |
| StoCFL: fluxo | CIFAR com 8 clientes e 2 rodadas; FEMNIST com pickles LEAF falsos | Os scripts rodam até o fim. A acurácia não foi medida. |
