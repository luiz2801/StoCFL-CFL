# Ideias para contornar o limite de memória no StoCFL

Rascunho de 5 de dezembro de 2026, revisto no mesmo dia (D-143). Parte da leitura do artigo do StoCFL ([StoCFL.pdf](../artigos/StoCFL.pdf), Algoritmo 1 e Eqs. 2 e 3), do código em `projetos/StoCFL/stocfl/` (`treino.py`, `memoria.py`, `servidor.py`, `similaridade.py`) e dos resultados da D-121 e dos controles das D-124, D-127 e D-128, resumidos em [artigo-memoria-d121.md](artigo-memoria-d121.md).

**Escopo.** Só entram **mudanças no algoritmo do StoCFL**: no `Ψ`, na regra de fusão, no centro do cluster, no treino bi-nível e na agregação. Ficam de fora as soluções genéricas, que serviriam a qualquer método federado: mais épocas ou rodadas, outro `lr`, aumento de dados, outra rede, comprimir as imagens (D-143). Nenhuma ideia daqui foi implementada nem testada.

## 1. Diagnóstico

### 1.1 O que os resultados dizem

| Efeito do limite | Onde | Tamanho | Fonte |
|---|---|---|---|
| Clusterização | `Ψ amostra`, CIFAR, `q` alto | ARI cai em média 0,10 a 0,15; pior caso 0,81 → 0,28 (CIFAR-100, `k` = 4, `q` = 0,8) | artigo D-121, 6.2 |
| Clusterização | `Ψ inteiro` | nenhum (ARI `dcl` = `dsl` e `bcl` = `bsl`, ≤ 0,001) | artigo D-121, 6.5 |
| Acurácia | MNIST | ~0 | artigo D-121, 6.5 |
| Acurácia | CIFAR, grupos | `dcl − bsl` de −0,016 a −0,055 | Tabela 4 |
| Acurácia | CIFAR, Dirichlet | `dcl − dsl` de −0,07 a −0,10 | artigo D-121, 6.5 |

Um terceiro resultado sustenta várias ideias abaixo: **quando o StoCFL erra, ele fragmenta, não mistura.** Com `Ψ inteiro`, a homogeneidade fica em 1,00 até `q` = 0,8 em todas as montagens de grupos (Tabela 1), ou seja, os clusters são puros, e os membros de um mesmo cluster têm a mesma distribuição de dados.

### 1.2 Onde o limite age no algoritmo

- **No treino (Alg. 1, linhas 16, 21 e 22).** Cada cliente atualiza o modelo do cluster e o global só com a amostra da rodada (`m_i = min(n_i, limite)`, 86 no CIFAR), em `épocas × ⌈m_i/32⌉` passos: 15 por rodada no CIFAR, contra 40 no `bsl` e ~80 a 100 no `dsl` do Dirichlet. O custo em acurácia acompanha essa razão (~6× no Dirichlet, ~2,7× nos grupos, ~1,1× no MNIST). Depois, o FedAvg (linhas 17 a 19) faz a média de atualizações curtas e ruidosas, todas feitas em paralelo a partir do mesmo ponto: um cluster de 25 clientes vê 25 × 86 = 2.150 imagens na rodada, mas o modelo do cluster anda só 15 passos.
- **No `Ψ` (linhas 5 a 7).** O `Ψ` é calculado uma vez, na primeira rodada do cliente (invariante 3 de `servidor.py`). Com `Ψ amostra`, ele vem de 86 imagens da rodada 0 e nunca é refeito, e a fusão (linhas 11 a 13) é irreversível. Assim, o ruído de uma única amostra vira um erro permanente.

### 1.3 Três propriedades que o StoCFL pode explorar

1. **O limite é por cliente; o cluster não tem limite.** Como os clusters são puros (1.1), os membros são intercambiáveis, e juntos têm `Σ m_i` imagens por rodada. O algoritmo pode tratar o cluster como um cliente virtual com essa memória somada.
2. **A memória de parâmetros é livre; a de imagens, não** (D-118, itens 1 e 2a). Um resumo dos dados no espaço dos parâmetros, como um gradiente na âncora, não ocupa o orçamento. O `Ψ` já é isso: um gradiente que resume o dataset.
3. **Para o algoritmo, o cliente com memória limitada é um cliente cujos dados mudam a cada rodada:** ele só "tem" a amostra da vez. O artigo aponta isso como trabalho futuro (seção 6: um mecanismo dinâmico de entrada e saída dos clusters, para lidar com dados locais que mudam).

Todas as ideias abaixo respeitam as regras da D-118 (uma amostra por rodada, a mesma amostra nos dois treinos, sem percorrer o dataset para treinar), salvo onde está dito.

## 2. Mudanças no treino bi-nível (Bi-CFL)

### T1. Treino em cadeia dentro do cluster, com o global em paralelo

**Mudança.** Nas linhas 14 a 19 do Alg. 1, o modelo do cluster deixa de ser a média de atualizações paralelas. Os membros sorteados de cada cluster treinam **em sequência**: o primeiro parte de `θ_k`, treina na sua amostra e passa o modelo ao segundo, e assim por diante. O último devolve o novo `θ_k`. O modelo global continua em paralelo, com FedAvg (linha 17), porque ele mistura clusters diferentes, e treinar em sequência sobre dados non-IID é justamente o que a clusterização evita.

**Por que é específico do StoCFL.** Treinar em sequência só é seguro quando os dados dos participantes são parecidos, e é o próprio StoCFL que garante isso (1.3, item 1). A assimetria (cadeia no cluster, média no global) aproveita a estrutura bi-nível: cada nível recebe a agregação que combina com a heterogeneidade dele. O cluster passa a avançar `Σ passos_i` por rodada (25 × 15 = 375 num cluster de 25), e não 15, sem que nenhum cliente carregue mais que a própria amostra.

**Regras da D-118.** Respeitadas: cada cliente usa só a sua amostra da rodada. A comunicação é ilimitada (item 2a), mas a cadeia tem uma latência que a simulação não mede: a rodada leva `|c_k|` treinos em sequência. Na prática, pode-se limitar a cadeia a `L` membros (várias cadeias paralelas por cluster, com média no fim).

**Riscos.** (a) Um cluster misturado (homogeneidade < 1, como com `q` = 0,9) faz a cadeia oscilar entre distribuições. (b) Com muito mais passos por rodada, o `lr` atual pode divergir (D-127, D-128). (c) O último membro da cadeia pesa mais, e a ordem deve ser sorteada a cada rodada.

**Variante.** FedSGD dentro do cluster: a cada passo, cada membro calcula o gradiente num lote e o servidor faz a média. É o treino centralizado na união das amostras, com lote de `|c_k| × 32`. Dá menos passos que a cadeia, mas não tem a latência sequencial.

**Teste.** Como a partição do StoCFL não depende do treino (artigo D-121, 5.1), basta rodar o `dcl` com a cadeia nas mesmas sementes, `τ` e máquinas da D-121. A partição sai igual, e a diferença de acurácia é só do treino. A comparação é contra o `dcl` atual e o `bsl`. Isso também testa a hipótese de que o custo vem do número de passos.

**Código.** `servidor._treinar_rodada` e `treino.treinar` (que hoje treinam todos os clientes a partir do mesmo modelo), e os diagramas de atividades e de sequência do StoCFL.

### T2. `λ` ligado ao orçamento de memória

**Mudança.** Na Eq. 3, o `λ` passa a ser um `λ_k` por cluster, ou um `λ_i` por cliente, que cresce com a fração do dataset que fica fora da memória. Por exemplo: `λ_i = λ · n_i / m_i`, ou `λ_k = λ · Σ n_i / Σ m_i` sobre os membros.

**Por que é específico do StoCFL.** No Bi-CFL, o modelo global é o canal que traz conhecimento dos outros clusters (Eq. 3 e Fig. 2 do artigo). Quando o cliente vê só uma fração pequena dos seus dados, a atualização local é mais ruidosa, e faz sentido confiar mais no global, que agrega as amostras de todos os 100 clientes. O artigo já diz que o `λ` pode ser ajustado dinamicamente (seção 5.3) e que o melhor `λ` depende do cenário (Tabela 4). Aqui o ajuste segue uma quantidade que o cliente conhece: o seu `n_i / m_i`.

**Regras da D-118.** Respeitadas.

**Riscos.** Com `λ` alto, o cluster vira o global (no limite, o StoCFL vira o FedProx; seção 4 do artigo). A forma de `f(n_i/m_i)` é uma escolha a validar.

**Código.** `treino._treinar_com_termo_proximal` (o `mu` vira um valor por cliente) e a seção 4.9 do guia.

### T3. Memória de gradientes no cliente

**Mudança.** No `ClientProcedure` (linhas 20 a 23), o cliente guarda entre as rodadas um vetor de controle `c_i`, do tamanho do modelo, com a média móvel dos gradientes que já calculou nas amostras anteriores. No treino local, corrige o gradiente da amostra da vez: `g = ∇ℓ_S(θ) − c_i^S + c_i`, em que `c_i^S` é o gradiente da amostra no início da rodada. A correção puxa a atualização para o objetivo do dataset inteiro, e não só para o da amostra. É a ideia do SCAFFOLD e do SAGA, mas aqui contra o ruído de amostragem dentro do cliente, e não contra a heterogeneidade entre clientes.

**Por que é específico deste cenário.** Usa a assimetria do item 2 de 1.3: o cliente troca memória de imagens, que é cara, por memória de parâmetros, que é livre. Como no Bi-CFL há dois modelos, são dois vetores de controle: um para `θ_k` e outro para `ω`.

**Regras da D-118.** Respeitadas pela letra (o vetor é do tamanho do modelo, item 1), mas é preciso confirmar que guardar um estado de modelo entre as rodadas está dentro do espírito do item 2a.

**Riscos.** O vetor de controle fica velho quando o modelo anda muito entre as rodadas. Com todos os clientes em toda rodada (D-121), o atraso é de uma rodada só.

### T4. Amostragem coordenada pelo cluster

**Mudança.** Antes do treino (entre as linhas 13 e 14), o servidor define, para cada membro de um cluster, uma cota de classes para a amostra da rodada. O objetivo é que a **união** das amostras do cluster reproduza a distribuição de classes do cluster, ou cubra a cada rodada uma parte diferente dela, em vez de cada cliente sortear sozinho.

**Por que é específico do StoCFL.** Só faz sentido com clusters: é o cluster, e não o cliente, que tem de ver a distribuição inteira em cada rodada. Junta-se bem com a T1 (a cadeia percorre as cotas em sequência).

**Privacidade e informação.** O servidor precisa do histograma de rótulos de cada cliente. Uma possibilidade, a conferir, é que o `Ψ` já o revele: na âncora, o gradiente do viés da última camada é `Σ (softmax − one-hot)`, que é quase o histograma de rótulos. Se isso se confirmar, é também um achado sobre o que o `Ψ` vaza.

**Regras da D-118.** Respeitadas: continua uma amostra por rodada, só muda quem escolhe a composição.

## 3. Mudanças na clusterização (SFCC)

Estas ideias atacam o `Ψ amostra`. Com o `Ψ inteiro`, o limite não muda a clusterização (1.1), mas o `Ψ amostra` é o cenário mais restrito, em que o cliente nem percorre o dataset uma vez. As ideias C3 e C4 também ajudam no desbalanceamento, que é a causa da queda de ARI com `q` alto.

### C1. `Ψ` reobservado a cada rodada, com saída do cluster

**Mudança.** (a) Nas linhas 5 a 7, todo cliente sorteado envia o gradiente na âncora da amostra da rodada, e não só os ainda não observados. O servidor guarda a soma dos gradientes não normalizados `G_i = Σ_r g_i^r` e o total de imagens. O `Ψ_i` é `Normalize(G_i)`. Se as amostras forem blocos que se revezam sem repetição, depois de `⌈n_i/m_i⌉` rodadas a soma passou por cada imagem uma vez, e **`Ψ_i` fica igual ao `Ψ inteiro`**, sem que o cliente jamais carregue mais de uma amostra. (b) Depois da fusão (após a linha 13), entra um passo de **saída**: se o cosseno entre `Ψ_i` e o centro do seu cluster sem ele cair abaixo de `τ`, o cliente sai e volta a ser um cluster sozinho, que poderá se fundir de novo.

**Por que é específico do StoCFL.** Usa a âncora fixa (é ela que permite somar gradientes de rodadas diferentes) e implementa o mecanismo de entrada e saída que o artigo deixa para trabalho futuro (1.3, item 3). A fusão deixa de ser irreversível, então um erro cometido com um `Ψ` ainda imaturo pode ser corrigido.

**Regras da D-118.** Respeitadas, e de forma mais estrita que o `Ψ inteiro`: só a amostra da rodada é usada.

**Riscos.** Saídas e reentradas podem oscilar. Uma histerese (sair só abaixo de `τ − δ`) evita isso. O modelo do cluster que o cliente deixa não muda; o cliente que sai leva uma cópia dele, como na herança da divisão do CFL (D-058).

**Código.** Quebra a invariante 3 (`Ψ` calculado uma vez). Muda `servidor.executar` (fase 1), `treino.observar` (devolver o gradiente não normalizado e a contagem) e as seções 4.5 e 4.12 do guia e os diagramas.

### C2. Centro do cluster como o `Ψ` da união

**Mudança.** Na linha 9 do Alg. 1 (Eq. 2), o centro deixa de ser a média dos `Ψ_i` normalizados e passa a ser `Normalize(Σ_{i ∈ c_k} G_i)`: o gradiente na âncora da união dos dados vistos pelos membros. É o `Ψ(D^(k))` que a Eq. 2 aproxima pela média.

**Por que ajuda.** Com o `Ψ amostra`, o ruído do centro cai com o total de imagens do cluster (membros × rodadas, se combinado com a C1), e cada cliente pesa pelo que viu, e não um voto por cliente. As fusões entre clusters grandes ficam quase sem ruído, e o erro se concentra nas fusões de clientes sozinhos, que a C3 e a C4 tratam.

**Código.** `similaridade.centro_do_cluster` e o que o servidor guarda por cliente (`G_i` e a contagem, além do `Ψ_i`).

### C3. Fusão com margem de confiança

**Mudança.** Na linha 12, a condição `M_ij > τ` vira `M_ij − z · σ_ij > τ`, em que `σ_ij` é a incerteza do cosseno entre os dois centros. O cliente pode estimar a confiabilidade do seu `Ψ` sem custo de memória: divide a amostra em duas metades e envia também o cosseno entre os dois `Ψ` parciais (confiabilidade de metades, com a correção de Spearman-Brown). Uma variante é corrigir a atenuação: dividir o cosseno medido por `√(r_i r_j)`, a raiz do produto das confiabilidades, antes de comparar com `τ`.

**Por que ajuda.** Hoje o mesmo `τ` vale para um cliente de 50 imagens e para um cluster de 2.000. Um `Ψ` ruidoso tem cosseno menor com todos, e por isso o StoCFL fragmenta, que é o erro observado (1.1). A margem e a correção tornam o limiar comparável entre `Ψ` de qualidades diferentes. Isso vale tanto para o `Ψ amostra` quanto para os clientes pequenos do desbalanceamento.

**Código.** `servidor.fundir_clusters` e `treino.observar`.

### C4. Clientes com `Ψ` ruidoso entram por inferência, não por fusão

**Mudança.** Só os clientes com `Ψ` confiável (C3) participam das fusões das linhas 10 a 13. Os outros são atribuídos ao cluster mais próximo pela regra de inferência de clientes novos do próprio artigo (seção 4): o maior cosseno com os centros, `≥ τ` para entrar, senão um cluster novo. Eles não podem servir de ponte entre dois clusters. Com a C1, a confiabilidade cresce rodada a rodada, e o cliente é promovido a participante das fusões quando passa do limiar.

**Por que é específico do StoCFL.** Reaproveita um mecanismo do próprio artigo para outra finalidade. Também evita o encadeamento: na fusão transitiva (*single-linkage*), um cliente ruidoso no meio do caminho junta dois clusters que não deviam se juntar.

**Código.** `servidor.fundir_clusters` e a inferência, que está no [backlog](../backlog.md) e ainda não existe. A inferência quebra a invariante 5 da seção 4.5 do guia, como o backlog já registra.

## 4. Resumo

| Ideia | Ataca | Muda no Alg. 1 | Dentro da D-118? | Precisa de decisão sobre |
|---|---|---|---|---|
| T1 cadeia no cluster | acurácia | linhas 16 e 19 | sim | latência da cadeia; limite `L` |
| T2 `λ` pelo orçamento | acurácia | Eq. 3 | sim | forma de `f(n_i/m_i)` |
| T3 memória de gradientes | acurácia | linhas 21 e 22 | pela letra (item 1) | estado do cliente entre as rodadas |
| T4 amostragem pelo cluster | acurácia | entre 13 e 14 | sim | histograma de rótulos no servidor |
| C1 `Ψ` reobservado + saída | `Ψ amostra` | linhas 5 a 7, após 13 | sim, e mais estrito | fusão reversível |
| C2 centro pela soma | `Ψ amostra` | linha 9 (Eq. 2) | sim | — |
| C3 fusão com margem | `Ψ amostra`, desbalanceamento | linha 12 | sim | `z` ou correção da atenuação |
| C4 inferência para ruidosos | `Ψ amostra`, desbalanceamento | linhas 10 a 13 | sim | implementar a inferência (backlog) |

**Ordem sugerida.**

1. **T1**, porque é o maior efeito esperado em acurácia e o teste é limpo (mesma partição da D-121).
2. **C1 + C2**, testadas sem treino (`--train 0`), como a fase 1 da D-121, que é barata: o ARI contra o gabarito diz se o `Ψ amostra` reobservado alcança o `Ψ inteiro`.
3. **C3** e **C4**, que dependem da estimativa de confiabilidade.
4. **T2**, **T3** e **T4**.

Cada simulação segue as políticas 7, 8 e 9 do `CLAUDE.md`. Cada mudança de algoritmo atualiza o guia (seções 4.5, 4.9 e 4.16) e os diagramas do StoCFL (política 2).

## 5. Decisões em aberto

1. A cadeia da T1 é aceitável no cenário, sabendo que a simulação não mede a latência? Ou ela deve vir com um limite `L` de membros por cadeia?
2. O `Ψ amostra` é uma pergunta do estudo (C1 a C4 valem a pena), ou o `Ψ inteiro` encerra a questão da clusterização?
3. Fusões reversíveis (C1) e a inferência para os clientes ruidosos (C4) são aceitáveis, sabendo que mudam duas invariantes do servidor?
4. O servidor pode conhecer o histograma de rótulos dos clientes (T4)?
