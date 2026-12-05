# StoCFL com clientes desbalanceados e memória limitada: metodologia, variáveis e simulações

Rascunho de 30 de novembro de 2026, escrito a partir do notebook [memoria-d121.ipynb](../../projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb) e das decisões D-118 a D-122 de [decisoes.md](../decisoes.md). Os números vêm do JSON `projetos/algoritmos/logs/resultados-memoria-d121.json.gz`.

## Resumo

Medimos o quanto o StoCFL (Zeng et al.), um método de aprendizado federado com clusterização estocástica de clientes, acerta os grupos de clientes quando os clientes têm **quantidades diferentes de dados** e **só cabem poucas imagens na memória** a cada rodada. Cada cliente guarda o seu dataset inteiro, mas treina, em cada rodada, só com uma amostra de até 339 imagens do MNIST ou 86 do CIFAR (520 KiB de memória, metade para as imagens). Simulamos 100 clientes em grupos de classes de dificuldade crescente (MNIST, CIFAR-10 e CIFAR-100) e em partições Dirichlet, com 4 sementes e dois modos de calcular a impressão digital dos clientes (no dataset inteiro ou só na amostra da rodada). O limiar de fusão `τ` e os parâmetros de treino foram escolhidos por dois Monte Carlo antes da simulação. No total foram 21.128 execuções. O StoCFL recupera os grupos exatamente até `q = 0,6` (e até 0,7 em parte das montagens), onde `q` mede o quanto os clientes de grupos diferentes se parecem, e fragmenta os grupos acima disso. Calcular a impressão digital só na amostra não muda nada no MNIST e piora o resultado no CIFAR quando `q` é alto. Uma comparação feita depois com o StoCFL convencional (clientes balanceados e sem limite de memória) e com dois controles (seção 6.5) mostra que o limite de memória não muda a clusterização, que a perda de ARI com `q` alto vem do tamanho desigual dos clientes, e que o limite custa de 0 (MNIST) a ~0,05 (CIFAR) de acurácia nos grupos. O `τ` foi escolhido com o gabarito e com as mesmas sementes que depois são relatadas, então os ARI são otimistas (seção 8).

## 1. Introdução

No aprendizado federado, vários clientes treinam um modelo sem compartilhar os dados. Quando os dados deles são muito diferentes (*non-IID*), um modelo só serve mal a todos, e uma saída é agrupar os clientes parecidos e dar um modelo a cada grupo (aprendizado federado agrupado, ou *clustered*). O StoCFL faz isso sem exigir que todos os clientes participem de toda rodada: cada cliente começa sozinho num grupo, e os grupos parecidos vão sendo fundidos à medida que os clientes aparecem.

Os cenários sintéticos usados até aqui neste repositório (rotação e grupos de classes) davam o mesmo tamanho a todos os clientes, e o treino usava todos os seus dados. Dois fatos práticos ficavam de fora. Primeiro, clientes reais têm quantidades muito diferentes de dados. Segundo, um dispositivo tem pouca memória, e o treino só pode usar a parte do dataset que cabe nela. Este trabalho pergunta: **o que muda no agrupamento e no aprendizado do StoCFL quando o tamanho dos clientes varia e a memória é o único limite?**

As perguntas concretas são quatro:

1. Até que ponto da dificuldade (`q`) o StoCFL recupera os grupos verdadeiros, com clientes desbalanceados e memória limitada?
2. Quando ele erra, erra por misturar grupos ou por fragmentá-los?
3. Calcular a impressão digital do cliente só na amostra de memória (e não no dataset inteiro) piora o agrupamento?
4. Como o resultado muda com a base de dados (MNIST, CIFAR-10, CIFAR-100) e com o tipo de heterogeneidade (grupos de classes ou Dirichlet)?

## 2. O StoCFL em poucas linhas

Cada cliente `i` tem um dataset `D_i`. O servidor fixa um **modelo âncora** `ω₀`, os pesos iniciais do modelo, que nunca muda. Na primeira vez que o cliente participa, ele calcula, sem treinar, o gradiente da perda no modelo âncora sobre o seu dataset e o normaliza:

`ψ_i = Normalize(∇ℓ(ω₀; D_i))`

É a **impressão digital** do cliente: clientes com a mesma distribuição de dados produzem vetores `ψ` quase paralelos. Como todos usam a mesma âncora, impressões calculadas em rodadas diferentes são comparáveis, e é isso que permite agrupar com participação parcial.

A cada rodada, o servidor sorteia os clientes que participam, calcula o centro de cada grupo (a média das impressões de **todos** os seus membros) e o cosseno entre os centros dos grupos sorteados. Percorre os pares do mais parecido para o menos parecido e **funde** os grupos cujo cosseno passa de um limiar `τ`, parando no primeiro par que não passa. A fusão é transitiva e nunca é desfeita: um erro de fusão é permanente. Com `τ = 1`, ninguém se funde; com `τ = −1`, todos se fundem num grupo só.

O treino é **bi-nível**. Cada cliente sorteado treina duas coisas a partir do que o servidor envia: o modelo do seu grupo, com um termo proximal que o puxa para o modelo global, `perda = entropia cruzada + (μ/2)·‖w − w_global‖²`, e o modelo global, com entropia cruzada pura. O servidor faz a média (FedAvg) de cada um.

## 3. O cenário estudado

### 3.1 Clientes e memória

São **`n = 100` clientes, todos participando de toda rodada**, por 50 rodadas de treino. Cada cliente guarda o dataset inteiro, de qualquer tamanho `n_i`. A memória disponível para as imagens de treino é o **único gargalo**: computação, número de épocas, armazenamento e o tamanho do modelo não são limitados.

O orçamento é a memória do dispositivo vezes a fração que pode ir para o treino: **520 KiB × 0,5 = 266.240 bytes**. Contando cada imagem em uint8 e sem o rótulo (784 bytes no MNIST, 3.072 no CIFAR), cabem **339 imagens do MNIST** ou **86 do CIFAR**. Em cada rodada, cada cliente carrega **uma única amostra** de `m_i = min(n_i, limite)` imagens, sorteada sem reposição do seu dataset, e treina todas as épocas, do modelo do grupo e do global, só com ela. A amostra muda de rodada para rodada e depende só da semente, da rodada e do cliente (não da ordem em que os clientes treinam). Um cliente que cabe inteiro na memória treina exatamente como sem o limite.

O FedAvg do modelo global e o de cada grupo são **ponderados por `m_i`**: quem treinou com mais imagens na rodada pesa mais.

### 3.2 Os dois modos da impressão digital

Com memória limitada, há duas maneiras de calcular `ψ_i`:

- **`Ψ inteiro`**: o gradiente é acumulado sobre o dataset inteiro do cliente, carregando de cada vez um lote que cabe na memória. É um gradiente, sem passo de treino, calculado uma vez, e dá o mesmo vetor que o cálculo sem limite (a diferença numérica é da ordem de 10⁻⁸).
- **`Ψ amostra`**: o gradiente é calculado só sobre a amostra da rodada em que o cliente é observado. O vetor fica mais ruidoso, em especial nos clientes grandes, que têm muito mais imagens do que a amostra.

### 3.3 Os dados

Os clientes recebem dados de três bases (MNIST, CIFAR-10 e CIFAR-100) de dois modos.

**Grupos de classes, com gabarito.** Os clientes são divididos em grupos que têm classes diferentes, e o cliente `i` pertence ao grupo `⌊i·k/n⌋`. No MNIST e no CIFAR-10, são **4 grupos** de classes: {0, 1, 2}, {3, 4}, {5, 6} e {7, 8, 9}. No CIFAR-100, as 20 superclasses são divididas em blocos contíguos: **4 grupos** de 5 superclasses (25 classes) ou **20 grupos** de uma superclasse (5 classes). O teste de cada grupo é o conjunto de teste das classes dele.

A dificuldade é controlada pela **mistura `q`**, de 0,5 a 0,9. As amostras de cada grupo são embaralhadas, uma fração `1 − q` vai, em fatias iguais, para os clientes do próprio grupo, e o resto é espalhado por igual entre os 100 clientes. Cada imagem é usada uma vez. Com grupos de tamanho igual, cada cliente fica com cerca de `1 − q + q/k` das suas imagens vindas do próprio grupo. No CIFAR-100 com 4 grupos, por exemplo, são 62,5% com `q = 0,5` e 32,5% com `q = 0,9`, contra 25% se os clientes fossem idênticos; com 20 grupos, 52,5% e 14,5%, contra 5%. No MNIST os grupos de 3 classes são maiores que os de 2, e a fração varia entre os grupos. Com `q = 1` não haveria grupos, e com `q` alto os grupos ficam quase indistinguíveis.

O **desbalanceamento** vem depois: de cada fatia, o cliente fica com `n_i` imagens sorteadas entre **50 e 400** (uniforme), o que mantém a composição de classes dele. Com isso, o limite de memória age em 13% dos clientes do MNIST (339 imagens) e em 90% dos clientes do CIFAR (86 imagens).

**Dirichlet.** A proporção de cada classe entre os clientes é sorteada de uma distribuição de Dirichlet com parâmetro `α` (0,5 ou 1,0; menor `α`, clientes com menos classes), com o procedimento do FedLab, e cada cliente tem pelo menos 50 imagens. Os tamanhos são os do próprio particionador, sem `n_i` sorteado: de no mínimo 50 até 1.609 imagens no MNIST, com mediana entre 503 e 614 nas três bases, de modo que o limite de memória age em 92% a 100% dos clientes. Não há grupos verdadeiros.

### 3.4 O gabarito do Dirichlet

Para medir a clusterização no Dirichlet é preciso um gabarito construído: agrupamos os clientes pelas **proporções de classes** de cada um, com ligação de Ward (Ward, 1963), e escolhemos o número de grupos, entre 2 e 40, pela maior silhueta (Rousseeuw, 1987). É um gabarito fraco: a silhueta média fica entre 0,04 e 0,25 (Tabela 2), e o número de grupos escolhido varia muito entre as sementes. Por isso as métricas do Dirichlet devem ser lidas com cautela.

## 4. As variáveis

### 4.1 Fatores do experimento

| Variável | Valores | Papel |
|---|---|---|
| Base de dados | MNIST, CIFAR-10, CIFAR-100 | MNIST usa um MLP (784 → 2048 → 10); CIFAR-10, uma CNN de duas convoluções; CIFAR-100, uma CNN de três blocos de convolução. |
| Tipo de dados | grupos de classes; Dirichlet | Com ou sem gabarito. |
| Nº de grupos `k` | 4 (as três bases); 20 (só CIFAR-100) | Só nos grupos de classes. |
| Mistura `q` | 0,5; 0,6; 0,7; 0,8; 0,9 | Dificuldade: quanto maior, mais os grupos se confundem. |
| `α` | 0,5; 1,0 | Heterogeneidade do Dirichlet. |
| Modo do `Ψ` | inteiro; amostra | Como a impressão digital é calculada. |
| Semente | 0, 1, 2, 3 | Partição dos dados, tamanhos, amostras e sorteios. |

São 20 configurações de grupos (4 montagens × 5 valores de `q`) e 6 de Dirichlet (3 bases × 2 valores de `α`), que, com as 4 sementes, dão 104 conjuntos de dados, e 208 com os dois modos do `Ψ`.

### 4.2 Parâmetros fixos

| Parâmetro | Valor |
|---|---|
| Clientes `n` e participação | 100, todos em toda rodada |
| Memória | 520 KiB, metade para as imagens (339 imagens no MNIST, 86 no CIFAR) |
| Tamanho dos clientes (grupos) | de 50 a 400 imagens, uniforme |
| Rodadas | 20 no Monte Carlo do `τ` (sem treino) e 50 com treino |
| Lote | 32 |
| Peso proximal `μ` | 0,05 |
| Otimizador | SGD, sem momentum |
| FedAvg | ponderado pelas imagens usadas na rodada |

### 4.3 Parâmetros escolhidos por Monte Carlo

| Parâmetro | Escolhido por | Valor |
|---|---|---|
| Limiar de fusão `τ` | maior ARI médio nas 4 sementes (seção 5,1) | um por configuração e modo do `Ψ`, de 0,19 a 0,84 (Tabelas 1 e 2) |
| Taxa de aprendizado `lr` e épocas | maior nota de classificação (seção 5,2) | um par por base: `lr` ≈ 0,14 e 5 épocas nas três (Tabela 3) |

### 4.4 O que é medido

**De clusterização**, contra o gabarito, na última rodada:

| Métrica | O que mede |
|---|---|
| ARI | Concordância entre a partição e o gabarito, corrigida pelo acaso (Hubert e Arabie, 1985). 1 é igual ao gabarito, 0 é o acaso; dá 0 com tudo num grupo só e com cada cliente sozinho. |
| NMI | Informação mútua normalizada. |
| Homogeneidade | 1 se cada cluster só tem clientes de um grupo (pureza dos clusters). |
| Completude | 1 se cada grupo cabe inteiro num cluster. Cai com a fragmentação. |
| Medida V | Média harmônica da homogeneidade e da completude (Rosenberg e Hirschberg, 2007). |
| Pares juntos | Dos pares de clientes que **deveriam** estar juntos (mesmo grupo), a fração que está. |
| Pares separados | Dos pares que **deveriam** estar separados (grupos diferentes), a fração que está. |
| Precisão e F1 dos pares | Dos pares postos juntos, a fração que deveria estar; e a média harmônica dela com os pares juntos. |
| Fragmentação | Em média, em quantos clusters cada grupo está espalhado; 1 é o ideal. |
| Nº de clusters, maior cluster, isolados | O nº certo é `k`; no Dirichlet não há valor certo. |

**De aprendizado**: a acurácia, a precisão e o F1 do modelo do grupo de cada cliente, no conjunto de teste do grupo dele (no Dirichlet, no teste inteiro). São calculados por classe e **ponderados pela distribuição de rótulos do cliente**, porque o teste é balanceado e um cliente só se importa com as classes que tem. Só entram as classes que existem no teste, com os pesos renormalizados, e a precisão de uma classe que o modelo nunca previu conta como 0. O resultado é a média nos clientes. A nota de um par `lr`/épocas é a média dessas três medidas, nas rodadas 10, 20, 30, 40 e 50.

## 5. Metodologia

A simulação tem três fases, e cada fase usa o que a anterior escolheu.

### 5.1 Fase 1: Monte Carlo do `τ` (20.800 execuções)

A partição do StoCFL sozinho não depende do treino (a impressão digital usa só a âncora e os dados), então o `τ` pode ser escolhido sem treinar. Para cada um dos 104 conjuntos de dados (26 configurações × 4 sementes) e cada modo do `Ψ`, rodamos 20 rodadas sem treino, com **100 valores de `τ` sorteados uniformemente entre −0,5 e 0,95** (os mesmos em todas as configurações): 104 × 2 × 100 = 20.800 execuções.

O `τ` escolhido de cada configuração (26) e modo do `Ψ` (2), ou seja, 52 valores, é o de **maior ARI médio nas 4 sementes**, na rodada 20; quando vários `τ` empatam, usa-se o do meio dos empatados (nos grupos, em média, ~10 empatam, formando um platô). Só se usa o valor encontrado: a fase 3 não varia o `τ`.

### 5.2 Fase 2: Monte Carlo de `lr` e épocas (120 execuções)

Para cada base, sorteamos **40 pares** `(lr, épocas)`, com `lr` log-uniforme entre 0,001 e 0,2 e épocas em {1, 2, 3, 5}, e rodamos 50 rodadas de treino com o `τ` da fase 1. O cenário é o Dirichlet com `α = 0,5`, semente 0 e `Ψ inteiro`, o mesmo para as três bases. A nota do par é a descrita na seção 4.4. Escolhe-se um par por base, e ele vale para todas as montagens da base, inclusive os grupos de classes.

### 5.3 Fase 3: a simulação (208 execuções)

Cada um dos 104 conjuntos de dados (26 configurações × 4 sementes), nos dois modos do `Ψ`, roda 50 rodadas com treino, com o seu `τ` e o par `lr`/épocas da sua base. Como a partição do StoCFL não depende do treino, a partição de cada execução da fase 3 é a mesma da fase 1 no `τ` escolhido, o que foi conferido nas 208 execuções.

### 5.4 Execução e reprodutibilidade

As 21.128 execuções rodaram em duas máquinas (uma RTX A4000 e uma RTX 2070 SUPER), 13.008 numa e 8.120 na outra. Cada conjunto de dados (e as suas três fases) tem uma máquina fixa, definida antes de rodar, porque GPUs diferentes não dão resultados idênticos bit a bit. Todo o sorteio (os `τ`, os pares `lr`/épocas, os tamanhos e as amostras de cada rodada) usa geradores próprios com semente fixa, e uma execução repetida na mesma máquina dá o mesmo resultado. Um vigia independente da sessão relançou o que caísse e, no fim, gerou o JSON e conferiu-o contra os logs, sem erros (os `τ` recalculados do JSON, a igualdade das partições e o ARI recalculado).

## 6. Resultados

> **Aviso (atualizado em 4 de dezembro de 2026).** A acurácia do **CIFAR** nas seções 6.1 a 6.3 é a da simulação original, com `lr` ≈ 0,14, e a do **CIFAR-100** é afetada por divergência do treino: em 43 das 96 simulações do CIFAR-100, a perda virou `NaN` antes da rodada 50, e o modelo piorou. As métricas de clusterização não dependem do treino e continuam válidas. O CIFAR foi re-simulado com outro `lr`, sem divergência (D-127 e D-128), e a acurácia dessa re-simulação é a da seção 6.5. O [notebook](../../projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb) usa no CIFAR-100, em todas as seções, a acurácia, a precisão, o F1 e o modelo global dessa re-simulação, e não os das seções 6.1 a 6.3 (D-138).

### 6.1 Grupos de classes

A Tabela 1 mostra, para cada montagem e `q`, o `τ` escolhido, o ARI, o nº de clusters, a homogeneidade, a completude e a acurácia ponderada, na rodada 50 (média das 4 sementes; cada par de números é `Ψ inteiro` / `Ψ amostra`).

**Tabela 1.** Grupos de classes, rodada 50.

| Montagem | `q` | `τ` | ARI | Clusters | Homog. | Compl. | Acurácia pond. |
|---|---|---|---|---|---|---|---|
| MNIST, 4 grupos | 0,5 | 0,51 / 0,51 | 1,000 / 1,000 | 4,0 / 4,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,972 / 0,972 |
| MNIST, 4 grupos | 0,6 | 0,56 / 0,56 | 1,000 / 1,000 | 4,0 / 4,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,969 / 0,969 |
| MNIST, 4 grupos | 0,7 | 0,64 / 0,64 | 1,000 / 1,000 | 4,0 / 4,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,966 / 0,966 |
| MNIST, 4 grupos | 0,8 | 0,75 / 0,75 | 0,950 / 0,950 | 7,8 / 7,8 | 1,00 / 1,00 | 0,90 / 0,90 | 0,961 / 0,961 |
| MNIST, 4 grupos | 0,9 | 0,84 / 0,84 | 0,337 / 0,329 | 47,5 / 48,8 | 0,90 / 0,90 | 0,42 / 0,41 | 0,952 / 0,952 |
| CIFAR-10, 4 grupos | 0,5 | 0,56 / 0,56 | 1,000 / 1,000 | 4,0 / 4,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,680 / 0,680 |
| CIFAR-10, 4 grupos | 0,6 | 0,51 / 0,51 | 1,000 / 1,000 | 4,0 / 4,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,629 / 0,629 |
| CIFAR-10, 4 grupos | 0,7 | 0,60 / 0,64 | 0,997 / 0,983 | 4,2 / 5,2 | 1,00 / 1,00 | 0,99 / 0,96 | 0,588 / 0,587 |
| CIFAR-10, 4 grupos | 0,8 | 0,56 / 0,60 | 0,990 / 0,822 | 4,8 / 11,2 | 1,00 / 0,92 | 0,98 / 0,79 | 0,529 / 0,510 |
| CIFAR-10, 4 grupos | 0,9 | 0,64 / 0,60 | 0,458 / 0,130 | 28,5 / 48,2 | 0,79 / 0,68 | 0,50 / 0,31 | 0,434 / 0,405 |
| CIFAR-100, 4 grupos | 0,5 | 0,27 / 0,30 | 1,000 / 0,997 | 4,0 / 4,2 | 1,00 / 1,00 | 1,00 / 0,99 | 0,151 / 0,151 |
| CIFAR-100, 4 grupos | 0,6 | 0,27 / 0,27 | 1,000 / 1,000 | 4,0 / 4,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,108 / 0,108 |
| CIFAR-100, 4 grupos | 0,7 | 0,31 / 0,27 | 0,943 / 0,794 | 8,2 / 11,0 | 1,00 / 0,90 | 0,89 / 0,78 | 0,164 / 0,169 |
| CIFAR-100, 4 grupos | 0,8 | 0,29 / 0,25 | 0,806 / 0,284 | 18,0 / 42,0 | 1,00 / 0,82 | 0,71 / 0,38 | 0,135 / 0,114 |
| CIFAR-100, 4 grupos | 0,9 | 0,25 / 0,22 | 0,084 / 0,011 | 43,5 / 35,2 | 0,58 / 0,40 | 0,28 / 0,21 | 0,108 / 0,092 |
| CIFAR-100, 20 grupos | 0,5 | 0,48 / 0,49 | 1,000 / 1,000 | 20,0 / 20,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,385 / 0,385 |
| CIFAR-100, 20 grupos | 0,6 | 0,48 / 0,48 | 1,000 / 1,000 | 20,0 / 20,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,254 / 0,254 |
| CIFAR-100, 20 grupos | 0,7 | 0,29 / 0,30 | 1,000 / 1,000 | 20,0 / 20,0 | 1,00 / 1,00 | 1,00 / 1,00 | 0,295 / 0,295 |
| CIFAR-100, 20 grupos | 0,8 | 0,30 / 0,31 | 0,997 / 0,947 | 20,2 / 23,8 | 1,00 / 1,00 | 1,00 / 0,97 | 0,119 / 0,117 |
| CIFAR-100, 20 grupos | 0,9 | 0,29 / 0,27 | 0,689 / 0,175 | 38,0 / 75,8 | 0,96 / 0,94 | 0,86 / 0,68 | 0,129 / 0,108 |

Quatro observações:

1. **Até `q = 0,6` o StoCFL recupera os grupos exatamente** (ARI 1, nº de clusters igual a `k`) em todas as montagens e nos dois modos do `Ψ`, com uma pequena exceção (CIFAR-100 com 4 grupos e `q = 0,5` com `Ψ amostra`, ARI 0,997). Com 20 grupos, o resultado exato vai até `q = 0,7`; no MNIST também, e no CIFAR-10 chega a 0,997 com `Ψ inteiro`.
2. **Acima disso o erro é de fragmentação, não de mistura.** A homogeneidade fica em 1,00 até `q = 0,8` (com `Ψ inteiro`) enquanto a completude e os pares juntos caem e o nº de clusters passa de `k`: os clusters continuam puros, mas cada grupo se espalha por vários. Só com `q = 0,9` a homogeneidade também cai (com `Ψ inteiro`, de 0,96 a 0,58, conforme a montagem). No MNIST com `q = 0,9` são ~48 clusters para 4 grupos, cada grupo espalhado por ~12.
3. **A ordem de dificuldade com `q = 0,9` e `Ψ inteiro`** é: CIFAR-100 com 20 grupos (ARI 0,69), CIFAR-10 (0,46), MNIST (0,34) e CIFAR-100 com 4 grupos (0,08). Com `q = 0,8`, o CIFAR-100 com 4 grupos (0,81) já fica atrás das outras. O CIFAR-100 com 4 grupos é o caso mais difícil de todos.
4. **A acurácia ponderada cai com `q`** (no CIFAR-10, de 0,68 a 0,43), mas não se deve ler isso só como efeito do agrupamento: com `q` alto, cada cliente passa a ter mais classes, e a tarefa fica mais difícil mesmo com um agrupamento perfeito.

### 6.2 `Ψ` inteiro × `Ψ` amostra

- **MNIST:** não há diferença (o ARI médio difere em −0,002 entre os modos). Com 339 imagens por amostra e clientes de 50 a 400 imagens, a amostra quase cobre o dataset.
- **CIFAR:** o `Ψ amostra` é pior quando `q` é alto, e a diferença média no ARI é de −0,10 no CIFAR-10, −0,15 no CIFAR-100 com 4 grupos e −0,11 com 20 grupos. Os casos mais extremos são o CIFAR-100 com 4 grupos e `q = 0,8` (ARI 0,81 contra 0,28), o CIFAR-100 com 20 grupos e `q = 0,9` (0,69 contra 0,17) e o CIFAR-10 com `q = 0,9` (0,46 contra 0,13). A explicação provável é que 86 imagens dão um gradiente mais ruidoso, e a separação entre grupos, que já é pequena com `q` alto, se perde nele; este estudo não testa a explicação.

### 6.3 Dirichlet

**Tabela 2.** Dirichlet, rodada 50 (média das 4 sementes).

| Dataset | `α` | Grupos do gabarito (média; mín–máx) | Silhueta | `Ψ` | `τ` | ARI | Homog. | Compl. | Juntos | Separados | Clusters | Acurácia pond. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MNIST | 0,5 | 15,0 (7–33) | 0,25 | inteiro | 0,79 | 0,469 | 0,83 | 0,71 | 0,53 | 0,96 | 29,2 | 0,961 |
| MNIST | 0,5 | 15,0 (7–33) | 0,25 | amostra | 0,79 | 0,487 | 0,84 | 0,72 | 0,53 | 0,97 | 28,8 | 0,961 |
| MNIST | 1,0 | 26,0 (8–37) | 0,20 | inteiro | 0,81 | 0,436 | 0,92 | 0,76 | 0,44 | 0,98 | 53,2 | 0,963 |
| MNIST | 1,0 | 26,0 (8–37) | 0,20 | amostra | 0,80 | 0,412 | 0,90 | 0,75 | 0,43 | 0,98 | 52,5 | 0,962 |
| CIFAR-10 | 0,5 | 10,0 (9–11) | 0,23 | inteiro | 0,78 | 0,449 | 0,87 | 0,63 | 0,40 | 0,97 | 36,0 | 0,572 |
| CIFAR-10 | 0,5 | 10,0 (9–11) | 0,23 | amostra | 0,77 | 0,410 | 0,82 | 0,62 | 0,39 | 0,96 | 35,0 | 0,567 |
| CIFAR-10 | 1,0 | 34,2 (28–40) | 0,20 | inteiro | 0,82 | 0,327 | 0,91 | 0,80 | 0,32 | 0,99 | 64,8 | 0,507 |
| CIFAR-10 | 1,0 | 34,2 (28–40) | 0,20 | amostra | 0,79 | 0,286 | 0,89 | 0,79 | 0,27 | 0,99 | 63,2 | 0,506 |
| CIFAR-100 | 0,5 | 9,2 (2–31) | 0,08 | inteiro | 0,40 | 0,038 | 0,88 | 0,22 | 0,03 | 0,99 | 83,8 | 0,166 |
| CIFAR-100 | 0,5 | 9,2 (2–31) | 0,08 | amostra | 0,19 | 0,055 | 0,04 | 0,57 | 0,98 | 0,06 | 2,0 | 0,163 |
| CIFAR-100 | 1,0 | 28,2 (2–39) | 0,04 | inteiro | 0,31 | 0,133 | 0,82 | 0,63 | 0,22 | 0,96 | 58,8 | 0,127 |
| CIFAR-100 | 1,0 | 28,2 (2–39) | 0,04 | amostra | 0,27 | 0,061 | 0,79 | 0,59 | 0,08 | 0,98 | 61,8 | 0,124 |

No MNIST e no CIFAR-10, o ARI contra o gabarito de Ward fica entre 0,29 e 0,49, com homogeneidade de 0,8 a 0,9, completude de 0,6 a 0,8 e entre 29 e 65 clusters: os clusters são razoavelmente puros e muito fragmentados, e os clientes que deveriam estar juntos raramente estão (pares juntos de 0,27 a 0,53). Os dois modos do `Ψ` ficam próximos. No CIFAR-100, o ARI é baixo (0,04 a 0,13 com `Ψ inteiro`), mas o gabarito também é o pior (silhueta de 0,04 e 0,08). Um caso merece atenção: no CIFAR-100 com `α = 0,5` e `Ψ amostra`, o Monte Carlo escolheu `τ = 0,19`, que junta quase todos os clientes em 2 clusters (homogeneidade 0,04, pares juntos 0,98); o melhor ARI entre os 100 `τ` era de apenas 0,055, então o `τ` "ótimo" é só o menos ruim.

### 6.4 Monte Carlo de `lr` e épocas

**Tabela 3.** Os pares escolhidos.

| Dataset | Escolhido | Nota | 2º colocado | Mediana dos 40 | Pior | Melhor nota com 1 / 2 / 3 / 5 épocas |
|---|---|---|---|---|---|---|
| MNIST | lr 0,1395, 5 épocas | 0,8740 | lr 0,1388, 5 épocas: 0,8737 | 0,6787 | 0,3232 | 0,771 / 0,851 / 0,871 / 0,874 |
| CIFAR-10 | lr 0,1388, 5 épocas | 0,3845 | lr 0,1395, 5 épocas: 0,3827 | 0,2094 | 0,1670 | 0,250 / 0,310 / 0,349 / 0,384 |
| CIFAR-100 | lr 0,1395, 5 épocas | 0,0801 | lr 0,1388, 5 épocas: 0,0800 | 0,0281 | 0,0151 | 0,032 / 0,050 / 0,062 / 0,080 |

Nas três bases, o par escolhido tem 5 épocas e `lr` ≈ 0,14, e o segundo colocado é praticamente empatado com ele (diferença de 0,0001 a 0,002 na nota). A melhor nota cresce com o número de épocas nas três bases, e o teto sorteado foi de 5 épocas e de `lr` = 0,182: os melhores valores podem estar fora do intervalo.

### 6.5 Comparação com o StoCFL convencional (D-124, D-127, D-128)

Depois da simulação, rodaram três condições de controle, com os mesmos `n`, rodadas, sementes, `q` e `Ψ inteiro` (D-124): **bsl**, clientes balanceados (225 imagens cada) e sem limite de memória, o StoCFL convencional e o *benchmark*; **dsl**, os mesmos clientes desbalanceados da simulação, sem limite; e **bcl**, balanceados com o limite de 520 KiB. A simulação deste artigo é o **dcl** (desbalanceados, com limite). Assim, `dcl − bsl` é o custo total, `bcl − bsl` o do limite de memória sozinho e `dsl − bsl` o do desbalanceamento sozinho. O Dirichlet só existe com clientes desbalanceados, então lá a comparação é `dcl − dsl`.

Sem limite de memória, o treino do CIFAR divergia com o par da fase 2 (`lr` ≈ 0,14). O CIFAR das quatro condições foi re-simulado com um par novo, escolhido sem limite e igual nas quatro (D-127: `lr` 0,09091 no CIFAR-10 e 0,01995 no CIFAR-100, 5 épocas). Como 24 simulações do CIFAR-10 (17 do `bsl` e 7 do `dsl`) ainda divergiram, só elas foram refeitas com `lr` 0,05274 (D-128). No fim, nenhuma das 552 simulações diverge. A partição das re-simulações é igual à original, rodada a rodada. O MNIST não divergiu e usa o par da fase 2 nas quatro condições.

**Tabela 4.** Grupos de classes, rodada 50, `Ψ inteiro`, média das 4 sementes: ARI e acurácia ponderada do `bsl` e do `dcl`, e a diferença de acurácia de cada condição para o `bsl` (negativo é pior que o *benchmark*).

| Montagem | `q` | ARI bsl / dcl | Acurácia bsl / dcl | dcl − bsl | bcl − bsl | dsl − bsl |
|---|---|---|---|---|---|---|
| MNIST, 4 grupos | 0,5 | 1,00 / 1,00 | 0,972 / 0,972 | 0,000 | 0,000 | 0,000 |
| MNIST, 4 grupos | 0,9 | 0,64 / 0,34 | 0,954 / 0,952 | −0,002 | 0,000 | −0,001 |
| CIFAR-10, 4 grupos | 0,5 | 1,00 / 1,00 | 0,707 / 0,690 | −0,017 | −0,011 | −0,016 |
| CIFAR-10, 4 grupos | 0,9 | 0,67 / 0,46 | 0,487 / 0,432 | −0,055 | −0,035 | −0,010 |
| CIFAR-100, 4 grupos | 0,5 | 1,00 / 1,00 | 0,228 / 0,185 | −0,043 | −0,038 | +0,014 |
| CIFAR-100, 4 grupos | 0,9 | 0,09 / 0,08 | 0,102 / 0,066 | −0,035 | −0,034 | +0,004 |
| CIFAR-100, 20 grupos | 0,5 | 1,00 / 1,00 | 0,413 / 0,397 | −0,016 | −0,005 | −0,002 |
| CIFAR-100, 20 grupos | 0,9 | 0,83 / 0,69 | 0,167 / 0,150 | −0,017 | +0,004 | −0,002 |

O que a comparação mostra:

- **O limite de memória não muda a clusterização.** Com o `Ψ inteiro`, o ARI do `dcl` é igual ao do `dsl`, e o do `bcl` ao do `bsl` (no máximo 0,001 de diferença). A perda de ARI do *benchmark* para a simulação deste artigo vem do **tamanho desigual dos clientes**: ela é nula até `q` = 0,6 e cresce com `q` (MNIST `q` = 0,9: de 0,64 para 0,34).
- **A acurácia quase não muda no MNIST** (até 0,002 nos grupos e 0,009 no Dirichlet).
- **No CIFAR, o limite de memória custa acurácia.** Com 4 grupos, o `dcl` fica de 0,016 a 0,055 abaixo do `bsl` no CIFAR-10 (a diferença cresce com `q`) e de 0,03 a 0,05 abaixo no CIFAR-100. O `bcl` perde quase o mesmo, e o `dsl` fica perto do `bsl`: o custo vem sobretudo do limite, não do desbalanceamento. Com 20 grupos no CIFAR-100, a diferença fica abaixo de 0,02. No Dirichlet, o `dcl` fica de 0,07 a 0,10 abaixo do `dsl` no CIFAR-10 e ~0,10 no CIFAR-100.
- **Ressalva do CIFAR-10:** o `bsl` e o `dsl` misturam dois `lr` (0,05274 nas 24 refeitas, 0,09091 nas outras). No mesmo `q`, os dois dão acurácias próximas, exceto no `bsl` com `q` = 0,9 (0,430 na semente com o `lr` antigo, contra 0,50 a 0,52 nas refeitas). Com uma semente só, não dá para separar o efeito do `lr` do da semente.

## 7. Como ler o notebook

O [notebook](../../projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb) responde às perguntas da introdução. Ele só lê JSONs (o desta simulação e, na última seção, os das D-124, D-127 e D-128), não roda nada e confere os dados ao carregá-los.

| Seção do notebook | O que mostra | Pergunta |
|---|---|---|
| Tamanhos dos clientes e o limite | Histogramas de `n_i` com o limite de memória marcado. | Onde o limite age. |
| Os `τ` usados | Tabela do `τ` de cada configuração e modo do `Ψ`. | Consulta. |
| A clusterização na rodada 50: métricas por `q` | Nove painéis (ARI, homogeneidade, completude, pares juntos, pares separados, fragmentação, nº de clusters, acurácia ponderada e acurácia do modelo global no teste completo), com média e desvio das 4 sementes (D-136). | 1 e 2. |
| `Ψ` inteiro × amostra | Dispersão do ARI de um modo contra o outro e as 8 maiores perdas. | 3. |
| Medida V: `Ψ` inteiro × amostra | Medida V por `q` em cada montagem de grupos e por `α` no Dirichlet, com os dois modos do `Ψ` lado a lado, e as 8 maiores perdas do `Ψ` amostra. | 3. |
| Dirichlet | Barras das métricas por base e `α`. | 4. |
| Ao longo das rodadas | ARI, acurácia ponderada e acurácia do modelo global a cada rodada (uma figura para os grupos e outra para o Dirichlet) e, no Dirichlet, as oito métricas das barras rodada a rodada (uma figura por base, com os dois `α` e os dois modos do `Ψ`), recalculadas das partições. | Quando o agrupamento se estabiliza (no Dirichlet, até a rodada 4). |
| Resumo | Tabela com todas as configurações. | Consulta. |
| Benchmark (última seção) | As quatro condições (`bsl`, `dcl`, `dsl`, `bcl`) por `q`, o Dirichlet (`dcl` × `dsl`), a acurácia por rodada e a tabela do custo de cada condição contra o `bsl` (seção 6.5), com a acurácia ponderada e a do modelo global (D-136). | Quanto o limite de memória e o desbalanceamento custam. |

**Parâmetros do notebook.** `JSON` é o nome do arquivo em `logs/`; `ROUNDS_NOTA` são as rodadas em que a acurácia, a precisão e o F1 foram gravados (10, 20, 30, 40 e 50).

**Sem as fases de Monte Carlo (D-133).** O notebook mostra só a clusterização da simulação (fase 3). As curvas do ARI por `τ`, a conferência da escolha do `τ` e o Monte Carlo de `lr` e épocas (as fases 1 e 2 da seção 5) saíram dele; os resultados dessas fases continuam no JSON.

**Estruturas que ele monta.**

| Nome | O que é |
|---|---|
| `D` | O conteúdo do JSON: parâmetros, `τ` e pares sorteados, escolhas, partições, gabaritos e execuções (o notebook só usa as da fase 3). |
| `FIN` | Uma linha por execução da fase 3 (208): as métricas finais, a nota (`acc`, `prec`, `f1`), o `lr`, as épocas e o `τ`. Também `acc_g`, a acurácia do modelo global no teste completo na rodada 50 (D-136). No CIFAR-100, as métricas de treino (`acc`, `prec`, `f1`, `lr`) são as do `dcl` re-simulado na D-127 (D-138). |
| `TAB_TAU` | O `τ` de cada configuração e modo do `Ψ`, lido de `FIN` (o mesmo nas 4 sementes). |
| `CV` | Uma linha por execução e rodada da fase 3: o ARI, a acurácia ponderada e a do modelo global (`acc_g_r`) daquela rodada. |
| `CVD` | Uma linha por execução do Dirichlet e rodada (48 × 50), nos dois modos do `Ψ`: as métricas de clusterização recalculadas da partição da rodada e do gabarito, a acurácia ponderada (D-134) e a do modelo global (D-136). |
| `ACC_G` | A acurácia do modelo global no teste completo, rodada a rodada, por execução (208 × 50); no CIFAR-100, do `dcl` re-simulado na D-127 (D-136). |
| `LIMITE` | Imagens que cabem na memória, por base (339, 86 e 86). |

## 8. Limitações e ameaças à validade

1. **O controle sem limite de memória veio depois, com outro `lr` no CIFAR.** A simulação deste artigo usa sempre o limite de 520 KiB. A comparação da seção 6.5 com as condições sem limite usa, no CIFAR, uma re-simulação com outro par `lr`/épocas (D-127, D-128), porque o par da fase 2 divergia sem limite. Então a acurácia do CIFAR das seções 6.1 a 6.3 e a da seção 6.5 não são do mesmo treino, e o par do CIFAR-10 sem limite não é o mesmo em todas as simulações.
2. **Os ARI são otimistas.** O `τ` é escolhido com o gabarito (um oráculo, que não existe na prática) e com as mesmas 4 sementes cujos resultados depois são relatados, e a partição da fase 3 é a mesma da fase 1. O ARI relatado é, portanto, o melhor `τ` entre 100 para esses dados, e não o de um `τ` fixado antes. Em sistemas reais, o `τ` teria de ser calibrado sem gabarito.
3. **O gabarito do Dirichlet é fraco** (silhueta de 0,04 a 0,25). As métricas contra ele dependem de uma partição que é, ela mesma, uma escolha.
4. **O par `lr`/épocas foi escolhido numa só semente e num só cenário** (Dirichlet `α = 0,5`) e aplicado a todas as montagens, inclusive os grupos de classes, onde pode não ser o melhor. E os pares escolhidos estão na borda do intervalo sorteado (seção 6.4).
5. **A acurácia é mal comparável entre `q`**, porque `q` também muda o número de classes de cada cliente.
6. **A acurácia do CIFAR-100 é baixa** (acurácia ponderada de 0,09 a 0,39), com modelos pequenos e 50 rodadas; as conclusões sobre o CIFAR-100 apoiam-se mais na clusterização que no aprendizado. O modelo global foi gravado e está no notebook (D-136), mas não foi analisado neste texto, então não há comparação com o FedAvg ou com o modelo global. Além disso, o treino **divergiu** (perda `NaN`) em 43 das 96 simulações do CIFAR-100 (a partir da rodada 18), o que invalida a leitura da acurácia dessa base nas seções 6.1 a 6.3. A re-simulação da seção 6.5 não diverge (D-127).
7. **Um tamanho de cliente, uma memória.** Só se estudou 520 KiB com metade para as imagens, `n = 100` e tamanhos de 50 a 400 nos grupos. Outros tamanhos e outros orçamentos podem dar outro resultado.
8. **A explicação do `Ψ amostra` pior no CIFAR é uma hipótese**, não um resultado testado.

## Referências

- Zeng, D.; Hu, X.; Liu, S.; Yu, Y.; Wang, Q.; Xu, Z. *StoCFL: A stochastically clustered federated learning framework for Non-IID data with dynamic client participation*. Neural Networks 187 (2025) 107278. arXiv:2303.00897. Cópia em [StoCFL.pdf](../artigos/StoCFL.pdf).
- Sattler, F.; Müller, K.-R.; Samek, W. *Clustered Federated Learning: Model-Agnostic Distributed Multi-Task Optimization under Privacy Constraints*. arXiv:1910.01991.
- McMahan, H. B. et al. *Communication-Efficient Learning of Deep Networks from Decentralized Data*. AISTATS 2017 (FedAvg).
- Li, T. et al. *Federated Optimization in Heterogeneous Networks*. MLSys 2020 (FedProx, o termo proximal).
- Hsu, T.-M. H.; Qi, H.; Brown, M. *Measuring the Effects of Non-Identical Data Distribution for Federated Visual Classification*. arXiv:1909.06335 (partição Dirichlet).
- Hubert, L.; Arabie, P. *Comparing partitions*. Journal of Classification 2 (1985) (ARI).
- Rosenberg, A.; Hirschberg, J. *V-Measure: A conditional entropy-based external cluster evaluation measure*. EMNLP-CoNLL 2007 (homogeneidade, completude e medida V).
- Ward, J. H. *Hierarchical grouping to optimize an objective function*. Journal of the American Statistical Association 58 (1963).
- Rousseeuw, P. J. *Silhouettes: a graphical aid to the interpretation and validation of cluster analysis*. Journal of Computational and Applied Mathematics 20 (1987).

Decisões do repositório que registram cada escolha: D-118 (desenho do cenário), D-120 (implementação e FedAvg ponderado), D-121 (a simulação), D-122 (o notebook), D-124 (os controles), D-127 e D-128 (a re-simulação do CIFAR) e D-129 (a comparação no notebook), em [decisoes.md](../decisoes.md); o código e as flags estão na seção 4 do [guia técnico](../guia.md).
