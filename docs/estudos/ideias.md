# Ideias para contornar o limite de memória no StoCFL

Rascunho de 5 de dezembro de 2026. Parte da leitura do artigo do StoCFL ([StoCFL.pdf](../artigos/StoCFL.pdf)), do código em `projetos/StoCFL/stocfl/` (sobretudo `treino.py`, `memoria.py`, `servidor.py` e `similaridade.py`) e dos resultados da simulação da D-121 e dos controles das D-124, D-127 e D-128, resumidos em [artigo-memoria-d121.md](artigo-memoria-d121.md). Nenhuma ideia daqui foi implementada nem testada: cada uma é uma hipótese, com o teste que a confirmaria ou derrubaria.

## 1. O que os resultados dizem sobre a memória

O limite de memória (520 KiB × 0,5, ou seja, 339 imagens do MNIST e 86 do CIFAR por rodada) produz dois efeitos diferentes. É preciso separá-los, porque as soluções são outras.

| Efeito | Onde aparece | Tamanho | Fonte |
|---|---|---|---|
| **Clusterização** | Só com `Ψ amostra`, no CIFAR e com `q` alto | ARI cai em média 0,10 a 0,15; no pior caso de 0,81 para 0,28 (CIFAR-100, `k` = 4, `q` = 0,8) | artigo D-121, 6.2 |
| **Clusterização** | Com `Ψ inteiro` | **Nenhum**: o ARI do `dcl` é igual ao do `dsl` e o do `bcl` ao do `bsl` (diferença ≤ 0,001) | artigo D-121, 6.5 |
| **Acurácia** | MNIST | ~0 (até 0,002 nos grupos e 0,009 no Dirichlet) | artigo D-121, 6.5 |
| **Acurácia** | CIFAR, grupos | `bcl − bsl` de +0,004 a −0,038 e `dcl − bsl` de −0,016 a −0,055, maior com `q` alto | Tabela 4 |
| **Acurácia** | CIFAR, Dirichlet | `dcl − dsl` de −0,07 a −0,10 | artigo D-121, 6.5 |

Duas conclusões já saem daqui:

1. **A clusterização não precisa ser resolvida**, desde que se use o `Ψ inteiro`. Ele é permitido pelas regras da D-118 (item 6a) e dá o mesmo vetor que o cálculo sem limite. O `Ψ amostra` só importa se o estudo quiser um cenário mais restrito, em que o cliente nem sequer possa percorrer o dataset uma vez (seção 4.6).
2. **O problema de verdade é a acurácia no CIFAR.** A queda de ARI com `q` alto vem do tamanho desigual dos clientes, não da memória (seção 6.5 do artigo da D-121), e fica fora deste documento, com uma nota na seção 7.

## 2. Onde o limite age no código

### 2.1 Treino: o limite corta passos de SGD, não só dados

Em `TreinadorClientes.treinar`, cada cliente carrega uma amostra de `m_i = min(n_i, limite)` imagens (`amostrar_da_rodada`) e roda `epochs` épocas sobre ela em lotes de 32 (`_treinar_sozinho` e `_treinar_com_termo_proximal`). Então o número de passos de SGD por rodada é:

`passos_i = épocas × ⌈m_i / 32⌉`

No CIFAR, com 5 épocas:

| Condição | Imagens por rodada | Passos por época | Passos por rodada |
|---|---|---|---|
| `bsl` (225 imagens, sem limite) | 225 | 8 | 40 |
| `bcl` (225 imagens, com limite) | 86 | 3 | 15 |
| `dsl`, grupos (50 a 400 imagens) | 50 a 400 | 2 a 13 (≈ 7,5 em média) | ≈ 37 |
| `dcl`, grupos | até 86 | 2 a 3 | ≤ 15 |
| `dsl`, Dirichlet (mediana ~500 a 600) | ~500 a 600 | ~16 a 20 | ~80 a 100 |
| `dcl`, Dirichlet | 86 | 3 | 15 |

**Hipótese H1: a maior parte do custo do limite em acurácia vem de haver menos passos de otimização por rodada, e não de o cliente ver menos imagens distintas.** Três indícios apoiam a hipótese:

- **O custo acompanha a razão de passos.** É de ~6× no Dirichlet do CIFAR (custo de 0,07 a 0,10), de ~2,7× nos grupos do CIFAR (até 0,055) e de ~1,1× no MNIST, onde o limite age só em 13% dos clientes dos grupos (custo ~0).
- **A acurácia sobe com as épocas, mesmo com o limite.** No Monte Carlo da fase 2, feito com limite, a melhor nota do CIFAR-10 sobe de 0,250 (1 época) para 0,310, 0,349 e 0,384 (5 épocas), e o teto sorteado foi de 5 épocas (Tabela 3). O melhor valor pode estar acima desse teto.
- **Sem o limite, o mesmo `lr` divergiu.** Nas D-127 e D-128, o par `lr` ≈ 0,14 só divergiu sem o limite, ou seja, com mais passos por rodada. A causa provável registrada é o número de passos.

As imagens distintas, por outro lado, quase não faltam. Em 50 rodadas, um cliente de 225 imagens sorteia 50 × 86 = 4.300 imagens, e cada imagem fica fora de uma rodada com probabilidade 1 − 86/225 ≈ 0,62. A chance de uma imagem nunca ser vista é 0,62⁵⁰ ≈ 4 × 10⁻¹¹.

Um detalhe do cenário `k` = 20 do CIFAR-100 não se explica só pela H1: ali, o `bcl − bsl` fica perto de 0 (−0,005 e +0,004). Talvez a tarefa de 5 classes por cluster convirja com menos passos, mas isso não foi testado.

### 2.2 `Ψ amostra`: uma única amostra, da rodada 0

O `Ψ` é calculado uma única vez por cliente (invariante 3 de `servidor.py`), na primeira rodada em que ele é sorteado. Na D-121 todos participam de toda rodada, então o `Ψ amostra` é o gradiente na âncora de **uma amostra de 86 imagens tirada na rodada 0**, e nunca é refeito. A fusão é irreversível e, no Dirichlet, a partição se estabiliza até a rodada 4. O ruído dessa amostra vira, portanto, um erro permanente de clusterização.

## 3. As regras do cenário (D-118)

Uma ideia só vale se respeitar as regras do cenário, ou se disser claramente qual delas muda. As regras que a D-118 fixou:

- **Permitido:** computação, número de épocas, armazenamento, comunicação e tamanho do modelo ilimitados (item 2a); calcular o `Ψ inteiro` percorrendo o dataset em lotes que cabem no orçamento, porque é um gradiente, sem passo de treino (item 6a); usar a mesma amostra nos dois treinos, o do cluster e o global (item 7).
- **Descartado pelo usuário:** percorrer o dataset inteiro em partes de 260 KiB, porque com computação infinita isso anularia o limite; sortear uma amostra por época; usar amostras diferentes para o treino do cluster e o global (alternativas da D-118).
- **Contagem:** imagens em uint8, sem o rótulo (item 3).

Com isso, as ideias se dividem em três grupos:

- **A, dentro das regras:** nada muda na D-118.
- **B, mudam a forma de guardar as imagens na memória:** precisam de uma decisão do usuário sobre a contagem dos bytes.
- **C, mudam a premissa do cenário.**

## 4. Ideias dentro das regras (grupo A)

### 4.1 A1: mais épocas, ou um número fixo de passos por rodada

**O quê.** Como a computação é ilimitada, o cliente pode fazer mais épocas sobre a mesma amostra. Uma variante é fixar os passos por rodada (por exemplo 40, os do `bsl`) e calcular as épocas de cada cliente como `⌈passos / ⌈m_i/32⌉⌉`. Isso devolve ao `dcl` a quantidade de otimização do `bsl`.

**Por que pode funcionar.** É o teste direto da H1 (seção 2.1). O Monte Carlo da fase 2 parou no teto de 5 épocas, ainda subindo.

**Riscos.** O cliente sobreajusta as 86 imagens; o termo proximal (`μ` = 0,05) segura o modelo do cluster, mas não o global, que treina com entropia cruzada pura. O `lr` que serve para 15 passos pode divergir com 40, como aconteceu nas D-127 e D-128. Por isso, o `lr` teria de ser reescolhido junto com as épocas.

**Custo.** As épocas não exigem código: basta `--epochs`. Os passos fixos exigem uma flag nova em `treino.py`.

**Teste mínimo.** Comparar `bcl` com 13 épocas (3 × 13 = 39 passos) contra o `bsl` com 5 épocas, no CIFAR-10, nos grupos com `q` = 0,5 e 0,9, nas 4 sementes e com o `lr` da D-127. Se o `bcl` alcançar o `bsl`, a H1 se confirma e o custo do limite é quase todo de otimização.

### 4.2 A2: amostragem sem reposição entre rodadas (cobertura cíclica)

**O quê.** Hoje, `sortear_amostra` sorteia cada rodada de forma independente: uma imagem pode voltar em rodadas seguidas enquanto outra espera. A troca é embaralhar o dataset do cliente uma vez por ciclo e entregar blocos consecutivos de `m_i` imagens, um bloco por rodada. Cada imagem aparece então exatamente uma vez a cada `⌈n_i / m_i⌉` rodadas. Continua sendo uma amostra por rodada.

**Por que pode funcionar.** É o equivalente, entre rodadas, do embaralhamento por época (*random reshuffling*), que tem variância menor que o sorteio com reposição. Também reduz a variância da composição de classes de rodada para rodada.

**Custo.** Pequeno: só `memoria.sortear_amostra` muda. A semente continua `(seed, ciclo, cliente)`, então o determinismo e a retomada se mantêm.

**Efeito esperado.** Pequeno sozinho, porque a cobertura já é quase total em 50 rodadas (seção 2.1). O valor maior vem da combinação com a ideia A6 (seção 4.6).

### 4.3 A3: amostra estratificada por classe

**O quê.** O cliente sorteia a amostra mantendo a proporção de classes do seu dataset: de cada classe `c`, tira `round(m_i × n_{i,c} / n_i)` imagens. Para isso precisa dos rótulos de todo o dataset, mas eles não entram no orçamento (D-118, item 3) e ocupam no máximo ~1,6 KB.

**Por que pode funcionar.** Com 86 imagens e 2 a 25 classes por cliente, o sorteio uniforme desvia bastante a proporção de classes da amostra em relação à do cliente. Esse desvio adiciona ruído ao treino e, sobretudo, ao `Ψ amostra`, porque na âncora (modelo aleatório) o gradiente da última camada depende muito da distribuição de rótulos.

**Variante sem mudar o sorteio.** Ponderar a perda de cada imagem por `(n_{i,c}/n_i) / (m_{i,c}/m_i)`. É um estimador não enviesado do gradiente do dataset inteiro, só por classe.

**Custo.** Pequeno: `memoria.sortear_amostra` passa a receber os rótulos.

### 4.4 A4: aumento de dados no dispositivo

**O quê.** Espelhamento horizontal e recorte aleatório com preenchimento, aplicados a cada lote no momento do treino. Nenhuma imagem a mais fica guardada, e a computação é livre.

**Por que pode funcionar.** Com 5 épocas (ou mais, pela A1) sobre 86 imagens, o modelo vê as mesmas imagens muitas vezes, e o aumento de dados torna cada passagem diferente. É a forma padrão de compensar datasets pequenos no CIFAR.

**Cuidado.** Muda o treino de todas as condições, então tem de valer também para o `bsl`, ou a comparação mistura dois efeitos. Não se aplica ao MNIST com espelhamento (os dígitos mudam de sentido). O `Ψ` tem de continuar sem aumento de dados, porque o artigo o define como função de `D`.

### 4.5 A5: compensar do lado do servidor

O servidor não tem limite. Duas alavancas que não tocam o cliente:

- **Momentum no servidor (FedAvgM) ou um otimizador adaptativo no servidor (FedAdam).** Suaviza o ruído das atualizações feitas com poucas imagens e acumula progresso entre as rodadas. Muda o algoritmo do artigo (o `G(·)` da Eq. 3 é o FedAvg), mas o próprio artigo diz que o `G(·)` é intercambiável (seção 4).
- **Ajustar `μ` (o `λ` do artigo).** Com atualizações locais mais ruidosas, um `μ` maior puxa os modelos dos clusters para o global, que agrega os dados de todos os clientes. A Tabela 4 do artigo mostra que o melhor `λ` depende do cenário, e a D-121 fixou `μ` = 0,05 sem variar.

Os dois precisam de decisão do usuário, porque afastam o StoCFL do texto do artigo (D-014).

### 4.6 A6: o `Ψ` com memória limitada

Se o estudo mantiver o `Ψ amostra` como cenário, há três caminhos, do mais forte para o mais fraco:

1. **`Ψ` acumulado ao longo das rodadas, com cobertura cíclica (A2 + acumulação).** O `Ψ` é `Normalize(Σ ∇ℓ(ω₀; x))` com a perda somada (`reduction="sum"` em `calcular_psi`), e a âncora `ω₀` não muda. Então o cliente pode somar, rodada a rodada, o gradiente da amostra de cada rodada. Com a cobertura cíclica, depois de `⌈n_i / m_i⌉` rodadas a soma passou por cada imagem exatamente uma vez e **é igual ao `Ψ inteiro`**, sem nunca carregar mais de uma amostra por rodada. O vetor acumulado tem o tamanho do modelo, que não entra no orçamento (D-118, item 1). O atraso é de até 5 rodadas nos grupos do CIFAR (400/86) e maior no Dirichlet. Como a fusão é irreversível, o servidor teria de esperar o ciclo de cada cliente antes de deixá-lo se fundir (o cliente ficaria "não observado" até lá), ou aceitar um `Ψ` parcial e atualizá-lo. Isso quebra a invariante 3 (`Ψ` calculado uma vez) e exige atualizar o guia, os diagramas e a seção 4.5.
2. **Amostra estratificada ou reponderada por classe (A3).** Mais barato, mas só corrige a parte do ruído que vem da proporção de rótulos.
3. **Corrigir a atenuação do cosseno.** O ruído de um `Ψ` reduz o cosseno medido em relação ao verdadeiro por um fator `√(r_i r_j)`, em que `r` é a confiabilidade de cada vetor. O cliente pode estimar a sua dividindo a amostra em duas metades e enviando o cosseno entre os dois `Ψ` parciais (correção de Spearman-Brown). O servidor divide então o cosseno entre centros por `√(r_i r_j)` antes de comparar com `τ`. Assim o `τ` passa a valer o mesmo para clientes grandes e pequenos, o que ajudaria também no desbalanceamento (seção 7).

## 5. Ideias que mudam a forma de guardar as imagens (grupo B)

Estas ideias aumentam o número de imagens que cabem nos 266.240 bytes. Elas mudam a regra de contagem da D-118 (item 3: uint8, sem rótulo), então precisam de uma decisão do usuário.

### 5.1 B1: compressão sem perda na memória

O cliente guarda a amostra comprimida (PNG ou zlib) e descomprime um lote de cada vez para treinar. Os dados não mudam, só cabem mais imagens. O MNIST tem a maior parte dos pixels em zero e deve comprimir várias vezes; o CIFAR, que são fotos, comprime bem menos. **Os ganhos precisam ser medidos antes**: os datasets não estão nesta máquina, e nenhum número foi calculado. Como cada imagem comprimida tem um tamanho, o limite deixa de ser um número fixo de imagens: a amostra é preenchida até o orçamento acabar, e `memoria.limite_de_imagens` vira uma função da amostra.

O lote descomprimido (32 imagens em float32) já existe hoje e não é contado, então a contagem não fica menos honesta do que é.

### 5.2 B2: compressão com perda

JPEG com qualidade fixa, 4 bits por canal em vez de 8 (o dobro de imagens) ou resolução menor. Cabem mais imagens, mas a entrada do modelo muda, e o teste tem de passar pela mesma degradação, ou o modelo treina numa distribuição e é testado em outra.

### 5.3 B3: escolher quais imagens carregar (coreset)

O cliente escolhe as `m_i` imagens mais úteis, por exemplo as de maior perda no modelo atual. Para isso precisa de uma passada de inferência pelo dataset inteiro, em lotes, como o `Ψ inteiro` faz. A D-118 só abriu exceção para o `Ψ`, e uma passada de seleção a cada rodada fica perto da alternativa que o usuário descartou ("percorrer o dataset inteiro em partes"). Por isso está no grupo B, como zona cinzenta, e não no A.

## 6. Mudar a premissa do cenário (grupo C)

- **C1: percorrer o dataset em partes.** É o `dsl`: o teto do que se pode recuperar. A D-118 descartou essa opção, porque com computação infinita ela anula o limite. Serve de referência para medir quanto cada ideia do grupo A recupera.
- **C2: trocar o gargalo de memória por um orçamento de leitura ou de energia.** Uma observação sobre o modelo atual: o SGD só precisa de um lote (32 imagens) na memória de cada vez, então um limite só de memória, com computação e armazenamento infinitos, não impediria fisicamente o cliente de percorrer o dataset. O que torna a ideia cara num dispositivo real é a leitura do armazenamento e a energia. Um orçamento de **imagens lidas por rodada** (ou de passos por rodada) descreve melhor o dispositivo e daria sentido próprio às ideias A1 e A4. A mudança é de modelagem, não de código: o `limite` passaria a contar as leituras.
- **C3: contar também o modelo e as ativações.** A D-118 (item 1) deixou o modelo fora do orçamento, porque nenhum cabe em 520 KiB (`MLPMnist` 6,2 MiB, `CNNCifar100` 2,5 MiB, `CNNCifar10` 204 KiB). Se o objetivo é um microcontrolador real, o modelo tem de encolher (quantização em int8, modelos menores) e as ativações do lote também passam a contar. Seria um estudo diferente.

## 7. Fora do escopo, mas relacionado: o desbalanceamento

A perda de ARI com `q` alto vem do tamanho desigual dos clientes (`dsl − bsl`), e não da memória. A causa provável é que o `Ψ` de um cliente de 50 imagens é mais ruidoso que o de um de 400. Duas ideias acima também atacam isso: a correção da atenuação (seção 4.6, item 3) e uma variante dela, que é ponderar os membros no centro do cluster (`centro_do_cluster`, hoje uma média simples dos `Ψ` normalizados) pela confiabilidade ou por `n_i`. As duas mudam a Eq. 2 do artigo.

## 8. Ordem sugerida

| # | Ideia | Grupo | O que muda | Ganho esperado | Por que nesta ordem |
|---|---|---|---|---|---|
| 1 | Teste da H1: `bcl` com passos iguais aos do `bsl` (A1) | A | só flags | diz de onde vem o custo | Barato e decide o resto: se a H1 se confirmar, o problema é de otimização, e A1 + `lr` resolvem quase tudo. |
| 2 | Monte Carlo de épocas e `lr` com teto maior (A1) | A | só flags | alto no CIFAR, se a H1 valer | O teto de 5 épocas da fase 2 nunca foi testado. |
| 3 | Cobertura cíclica + estratificação (A2, A3) | A | `memoria.py` | pequeno no treino, maior no `Ψ amostra` | Pouco código, e prepara a ideia A6. |
| 4 | Aumento de dados (A4) | A | `treino.py` | médio no CIFAR | Muda todas as condições; melhor depois de entender a H1. |
| 5 | `Ψ` acumulado (A6) | A | `treino.py`, `servidor.py`, docs | recupera o `Ψ inteiro` | Só se o `Ψ amostra` for parte da pergunta do estudo. |
| 6 | Medir a compressão (B1) | B | nada, só uma medição | depende da medição | Decidir a regra de contagem só depois de ter os números. |
| 7 | Servidor: FedAvgM e `μ` (A5) | A | `servidor.py` | incerto | Afasta o StoCFL do artigo. |

Cada simulação dessas segue as políticas 7, 8 e 9 do `CLAUDE.md` (JSON no fim, execução fora da sessão, máquina fixa por job). Para comparar com a D-121, deve usar as mesmas sementes, `τ` e máquinas.

## 9. Decisões em aberto

1. O `Ψ amostra` continua sendo uma pergunta do estudo, ou o `Ψ inteiro` encerra a questão da clusterização?
2. A regra de contagem (uint8, sem rótulo) pode mudar para aceitar imagens comprimidas (grupo B)?
3. O gargalo deve continuar sendo só a memória, ou passar a ser também a leitura ou a energia (C2)?
4. Mudanças que afastam o StoCFL do artigo (A5, a ponderação do centro da seção 7) são aceitáveis neste estudo?
