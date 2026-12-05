# Dicionário das métricas da D-121

Consulta para ler o notebook [memoria-d121.ipynb](../../projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb) (D-122): o que cada métrica mede, em que faixa varia, **qual sentido é o melhor** e o que cuidar na leitura. As definições seguem a seção 4.4 do [artigo da D-121](artigo-memoria-d121.md) e foram conferidas contra o JSON `logs/resultados-memoria-d121.json.gz`: recalculando as sete métricas de clusterização das 208 execuções da simulação a partir da partição final e do gabarito, o resultado bate com o gravado (1.456 valores, nenhuma diferença acima de 0,001).

## Convenção

| Símbolo | Significa |
|---|---|
| ↑ | **Maior é melhor.** Quanto mais perto do teto (quase sempre 1), melhor. |
| ↓ | **Menor é melhor.** |
| `= k` | **Há um valor certo**, e o melhor é chegar nele, nem acima nem abaixo. |
| sem seta | Descreve os dados ou a execução. Não há melhor nem pior. |

Todas as métricas de clusterização comparam a partição do StoCFL **com o gabarito**, na rodada 50. Nos grupos de classes o gabarito é o grupo real do cliente. No Dirichlet não há grupo real: o gabarito é o agrupamento de Ward das proporções de classes, que é fraco (silhueta de 0,04 a 0,25), e por isso **nenhuma métrica de clusterização chega perto de 1 no Dirichlet, mesmo com o algoritmo funcionando**.

## Resumo

| Métrica | Faixa | Melhor | Valor ideal | O que um valor ruim indica |
|---|---|---|---|---|
| ARI | −0,5 a 1 (na prática, 0 a 1) | ↑ | 1 | Partição diferente do gabarito: clusters demais ou de menos. |
| Homogeneidade | 0 a 1 | ↑ | 1 | Clusters misturam grupos: fusão indevida. |
| Completude | 0 a 1 | ↑ | 1 | Um grupo se espalha por vários clusters: fragmentação. |
| Medida V | 0 a 1 | ↑ | 1 | Clusters misturados (homogeneidade baixa) ou grupos espalhados (completude baixa). |
| Pares juntos | 0 a 1 | ↑ | 1 | Clientes do mesmo grupo foram separados. |
| Pares separados | 0 a 1 | ↑ | 1 | Clientes de grupos diferentes foram juntados. |
| Fragmentação | 1 até o tamanho do grupo | ↓ | 1 | Os grupos estão espalhados por muitos clusters. |
| Nº de clusters | 1 a `n` | `= k` | 4 ou 20 nos grupos; **não há valor certo no Dirichlet** | Acima de `k`: fragmentação. Abaixo: fusão. |
| Acurácia ponderada | 0 a 1 | ↑ | 1 | O modelo do cluster erra as classes do cliente. |
| Precisão ponderada | 0 a 1 | ↑ | 1 | Idem, com o custo dos falsos positivos. |
| F1 ponderado | 0 a 1 | ↑ | 1 | Idem, equilibrando acerto e precisão. |
| Acurácia do modelo global | 0 a 1 | ↑ | 1 | O modelo único (FedAvg de todos os clientes) erra no teste completo. |
| Desvio entre as seeds | ≥ 0 | ↓ | 0 | O resultado depende da seed. |
| Δ ARI (`Ψ amostra` − `Ψ inteiro`) | −1 a 1 | ↑ | ≥ 0 | O `Ψ` da amostra é pior que o inteiro. |

## Métricas de clusterização, contra o gabarito

### ARI (*adjusted Rand index*) ↑

- **Faixa e melhor:** 1 é a partição igual ao gabarito, 0 é o que se esperaria de uma partição ao acaso. Quanto maior, melhor.
- **O que conta:** pares de clientes. Para cada par, vê se a partição e o gabarito concordam (juntos nos dois ou separados nos dois), corrigido pelo acaso.
- **Cuidado:** dá 0 com **tudo num cluster só** e com **cada cliente sozinho**, que são os dois extremos errados. Com clusters grandes e puros mais poucos clientes soltos, o ARI perde pouco, porque cada solto pesa em poucos pares. Quando os soltos são a maioria, ele cai: no MNIST com `q` = 0,9, o ARI médio é 0,34, com ~48 clusters, dos quais ~44 são de um cliente só. Leia o ARI junto com o nº de clusters.
- **No Dirichlet:** o teto de ~0,5 é do gabarito, não do algoritmo.

### Homogeneidade ↑

- **Faixa e melhor:** 0 a 1, e 1 é o melhor. Vale 1 quando **cada cluster tem clientes de um grupo só** (pureza dos clusters).
- **Cai quando:** o algoritmo funde grupos diferentes num cluster.
- **Cuidado:** não pune a fragmentação. **Cada cliente sozinho dá homogeneidade 1.** Homogeneidade 1 com muitos clusters não é acerto.
- **Extremo:** com tudo num cluster só, vale 0.

### Completude ↑

- **Faixa e melhor:** 0 a 1, e 1 é o melhor. Vale 1 quando **cada grupo cabe inteiro num cluster**.
- **Cai quando:** um grupo se espalha por vários clusters, ou seja, na fragmentação. É o par da homogeneidade.
- **Cuidado:** **com tudo num cluster só, vale 1** (nenhum grupo está espalhado). Por isso se lê junto com a homogeneidade, que vale 0 aí.

### Medida V (*V-measure*) ↑

- **Faixa e melhor:** 0 a 1, e 1 é o melhor. É a **média harmônica da homogeneidade e da completude** (`2·h·c / (h + c)`), então só vale 1 se as duas valem, e cai quando qualquer uma cai. O notebook a plota por `q` e por `Ψ` na seção final (D-126).
- **Diferença para a média simples:** a harmônica é puxada para a menor das duas. Homogeneidade 1 com completude 0,3 dá 0,46, e não 0,65.
- **Cuidado:** **não corrige o acaso**, ao contrário do ARI. **Cada cliente sozinho dá 0,46** com 4 grupos de 25 (0,79 com 20 grupos de 5), porque a homogeneidade é 1 e a completude, 0,30 (0,65). Só tudo num cluster dá 0 (a homogeneidade é 0). Com muitos clusters ela fica acima do ARI: no MNIST com `q` = 0,9, a medida V é 0,57 e o ARI, 0,34. Compare as curvas entre si, e não o valor com o do ARI.
- **Conferência:** a medida V gravada no JSON bate com a recalculada da partição final e do gabarito nas 208 execuções da simulação (diferença abaixo de 6e-5, o arredondamento gravado).

### Pares juntos ↑ e pares separados ↑

Os dois olham todos os pares de clientes e perguntam se a partição acertou o par.

- **Pares juntos:** dos pares que **deveriam** estar juntos (mesmo grupo), a fração que está. É a revocação dos pares. 1 é o melhor.
- **Pares separados:** dos pares que **deveriam** estar separados (grupos diferentes), a fração que está. 1 é o melhor.
- **Lidos juntos:** pares juntos baixo com pares separados alto é **fragmentação** (separou demais). Pares juntos alto com pares separados baixo é **fusão** (juntou demais). Só os dois altos é uma boa partição. Tudo num cluster dá juntos 1 e separados 0, e cada cliente sozinho dá o contrário.

### Fragmentação ↓

- **Faixa e melhor:** em média, em **quantos clusters cada grupo está espalhado**. 1 é o ideal (cada grupo num cluster). Quanto menor, melhor. Não tem teto: vai até o tamanho do grupo (25 com 4 grupos de 100 clientes, 5 com 20 grupos).
- **Cuidado:** com o nº de clusters, é um dos dois painéis sem teto em 1, e é o único em que menos é melhor. No MNIST com `q` = 0,9, fica em ~12.

### Nº de clusters `= k`

- **Melhor:** o certo é `k` (4 ou 20 nos grupos de classes). **Acima de `k` é fragmentação, e abaixo de `k` é fusão.** Nenhuma das duas direções é melhor.
- **No Dirichlet não há valor certo:** o gabarito de Ward tem um nº de grupos escolhido pela silhueta e muda entre as seeds. O nº de clusters descreve a granularidade, e não um erro.

### Resumo dos extremos

Com `n` = 100 clientes e 4 grupos de 25 (os valores são os mesmos com 20 grupos, exceto a completude, a medida V, a fragmentação e o nº de clusters):

| Partição | ARI | Homogeneidade | Completude | Medida V | Pares juntos | Pares separados | Fragmentação | Clusters |
|---|---|---|---|---|---|---|---|---|
| Igual ao gabarito | 1 | 1 | 1 | 1 | 1 | 1 | 1 | `k` |
| Tudo num cluster | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| Cada cliente sozinho | 0 | 1 | 0,30 (0,65 com 20 grupos) | 0,46 (0,79 com 20 grupos) | 0 | 1 | 25 (5 com 20 grupos) | 100 |

Nenhuma métrica sozinha basta: os dois extremos errados têm algum 1 (o ARI e a medida V são as exceções, mas o ARI dá 0 nos dois e a medida V dá 0,46 a cada cliente sozinho). Só o ARI mais o nº de clusters, ou a homogeneidade mais a completude, separam o acerto do erro.

### Outras métricas gravadas no JSON, não plotadas

| Métrica | O que é | Melhor |
|---|---|---|
| NMI | Informação mútua normalizada entre a partição e o gabarito, de 0 a 1. | ↑ |
| Precisão dos pares | Dos pares postos juntos, a fração que deveria estar. | ↑ |
| F1 dos pares | Média harmônica da precisão dos pares e dos pares juntos. | ↑ |
| Maior cluster | Nº de clientes do maior cluster. | sem seta |
| Isolados | Clusters de um cliente só. | ↓ nos grupos de classes |

## Métricas de aprendizado ↑

**Acurácia, precisão e F1 ponderados.** São do **modelo do cluster de cada cliente**, no conjunto de teste (no Dirichlet, o teste inteiro), calculados por classe e **ponderados pela distribuição de rótulos do cliente**, porque o teste é balanceado e um cliente só se importa com as classes que tem. Só entram as classes que existem no teste, com os pesos renormalizados, e a precisão de uma classe que o modelo nunca previu conta como 0. O resultado é a média nos clientes. **Maior é melhor nas três**, com teto em 1.

- **Referência de acaso:** um modelo que chuta tem acurácia perto de `1 / nº de classes` (0,1 no MNIST e no CIFAR-10, 0,01 no CIFAR-100). Uma acurácia baixa no CIFAR-100 (0,07 com 4 grupos e `q` = 0,9, com o treino da D-127, D-138) mostra que a tarefa é difícil (100 classes e 86 imagens por rodada), e não que o modelo falhou.
- **A acurácia não mede a clusterização.** No MNIST com `q` = 0,9, o ARI é 0,34 e a acurácia ponderada é 0,95, porque o MNIST se aprende bem mesmo com os clusters fragmentados. Os dois conjuntos de métricas respondem a perguntas diferentes, e um bom valor de um não garante o outro.

**Acurácia do modelo global (D-136).** Além dos modelos dos clusters, o StoCFL treina um **modelo global**: o FedAvg de todos os clientes, com a mesma amostra da rodada e só a entropia cruzada, sem termo proximal e sem depender da partição. O servidor o testa no teste de cada grupo, e o notebook junta os testes dos grupos, que formam o teste inteiro do dataset: a acurácia é o recall de cada classe ponderado pelo nº de amostras de teste dela (o MNIST não é balanceado; o CIFAR é). **Maior é melhor**, com teto em 1 e acaso em `1 / nº de classes`.

- **Um modelo para todos.** Mede um modelo único no problema inteiro (todas as classes), e não o modelo de cada cluster nas classes de cada cliente. Por isso a distância entre ela e a acurácia ponderada não é o ganho da clusterização: as duas não medem no mesmo teste.
- **Não mede a clusterização.** É a mesma nos dois modos do `Ψ` e não muda com `q` (MNIST 0,95; CIFAR-10 0,41 a 0,42; CIFAR-100 0,06 a 0,07 na D-121), porque o global treina com os dados de todos os clientes, e `q` só muda como eles se distribuem.
- **CIFAR-100:** vem da re-simulação da D-127 (`lr` 0,01995, sem divergência), com a mesma partição da D-121, como todas as métricas de aprendizado do CIFAR-100 no notebook (D-138). Com esse `lr` o global aprende devagar e fica em ~0,07.
- **Colapso.** A perda de teste gravada é só a dos clusters. Uma divergência do global aparece como a acurácia dele caindo ao nível do acaso depois de ter aprendido (abaixo de 1,5 / nº de classes até o fim, depois de passar de 3 / nº de classes): é o **×** do benchmark.

## Descrição dos dados

- **Limite de memória, tamanho do cliente e "acima do limite".** Descrevem os dados (a fração de clientes com mais imagens que o orçamento de memória). **Não têm melhor.** Servem para saber em quantos clientes o limite age.

## Comparações e dispersão

- **Barras de erro e desvio entre as seeds ↓.** O desvio padrão entre as 4 seeds. Menor é mais estável: um desvio grande diz que a média esconde seeds muito diferentes (por exemplo, uma que fragmentou e outra que não).
- **Δ ARI (`Ψ amostra` − `Ψ inteiro`) ↑.** Diferença entre os dois modos do `Ψ` na mesma configuração. Positivo ou zero: o `Ψ` calculado só na amostra não perde. **Negativo: perde.** Na figura de dispersão, é a distância abaixo da diagonal.
- **Linha cheia × tracejada.** Cheia é `Ψ inteiro` e tracejada é `Ψ amostra`. Não é bom nem ruim: são os dois modos comparados.

## Como combinar as leituras

| O que se vê | Leitura |
|---|---|
| ARI = 1, homogeneidade = 1, completude = 1, clusters = `k` | Recuperou o gabarito exatamente (o caso até `q` = 0,6). |
| Homogeneidade alta, completude baixa, clusters ≫ `k`, fragmentação alta | **Fragmentação:** clusters puros, mas pequenos, e o grupo se espalha. É o que acontece com `q` alto: no MNIST com `q` = 0,9, homogeneidade 0,90, completude 0,42 e ~48 clusters. |
| Homogeneidade e completude baixas ao mesmo tempo, ARI perto de 0 | O algoritmo não recupera o gabarito (o CIFAR-100 com 4 grupos e `q` = 0,9: ARI 0,08, homogeneidade 0,58, completude 0,28). |
| Completude 1, homogeneidade baixa, clusters < `k` | **Fusão:** grupos diferentes no mesmo cluster. |
| ARI alto, mas clusters > `k` | Clusters grandes e puros mais clientes soltos: o ARI perde pouco, e a fragmentação e os pares juntos mostram o resto. |
| Acurácia alta com ARI baixo | A tarefa é fácil para o modelo mesmo com a partição ruim (MNIST). |
