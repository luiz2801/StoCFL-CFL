# Cenários dos smoke tests da divisão pelo CFL

Explica os três cenários usados para testar a [hipótese da divisão](hipotese-stocfl-divisao-cfl.md): **tudo fundido**, **um encadeamento** e **controle**. Cada um foi rodado nas duas partições do MNIST, nos grupos de classes (o padrão de testes desde a [D-061](../decisoes.md)) e na rotação. Os números vêm dos smoke tests de 2026-11-12 (seções 13 e 14 da hipótese; [D-058](../decisoes.md) a D-061). Os gráficos estão no notebook [notebooks/divisao-cfl/grade-mnist.ipynb](../../projetos/algoritmos/notebooks/divisao-cfl/grade-mnist.ipynb), em especial na linha do tempo da evolução dos clusters (D-062).

## 1. O que é comum aos três

- **Clientes e grupos:** 40 clientes em 4 grupos de 10. O grupo de cada cliente é o gabarito.
  - **Grupos de classes** (`PARTICAO = "classes"`): MNIST sem rotação, com cada grupo só com as classes {0,1,2}, {3,4}, {5,6} ou {7,8,9}.
  - **Rotação** (`PARTICAO = "rotacao"`): MNIST inteiro em cada grupo, rotacionado em 0°, 90°, 180° ou 270°.
- **Treino:** todos os clientes participam de toda rodada, 40 rodadas, seeds 0 e 1, sem dropout.
- **O que muda de um cenário para outro é só o `τ`,** o limiar de cosseno do StoCFL. Ele foi escolhido para produzir um tipo de erro de clusterização, ou nenhum.
- **A janela de `τ`** é a faixa em que o StoCFL acerta os 4 grupos. Abaixo dela, grupos diferentes se fundem; acima, os grupos se fragmentam.

| Partição | Cosseno do `Ψ` dentro de um grupo | Entre grupos | Janela de `τ` |
|---|---|---|---|
| Grupos de classes | ≥ 0,99 | −0,19 a −0,33 (negativo: as classes não se sobrepõem) | ~(−0,19; 0,99) |
| Rotação | ≥ 0,96 | +0,18 a +0,29 | (0,29; 0,98) na seed 0 |

- **As quatro variantes comparadas:**
  - `nosplit`: o StoCFL sozinho;
  - `none`: o CFL divide, e nada impede que o StoCFL junte as partes de novo (sem memória);
  - `reanchor`: depois de cada divisão, o `Ψ` de todos é recalculado no modelo global treinado, o "novo modelo global";
  - `cannot_link`: os clientes separados por uma divisão não podem voltar a ficar juntos.
- **Como o CFL age em todos:**
  - só olha clusters em que algum par de clientes tem `Ψ` com cosseno ≤ `τ` (o pré-filtro, que é a ideia original);
  - nesses, divide quando a norma média das atualizações cai abaixo de `ε1` e a máxima fica acima de `ε2`;
  - corta pelo Algoritmo 1 do CFL e aceita o corte se `γ_max = 0.5` permitir.
  - `ε1` e `ε2` foram calibrados por partição: 0.07 e 0.378 nos grupos de classes, 0.09 e 0.146 na rotação.

## 2. Tudo fundido

**O que é.** O `τ` fica bem abaixo da janela, e os quatro grupos acabam num cluster só. É o pior caso para o StoCFL: o modelo desse cluster vira o modelo global, sem personalização nenhuma.

### Grupos de classes (`τ = −0.3`)

- **Como o StoCFL erra:** como todos os cossenos entre grupos (−0,19 a −0,33) estão quase todos acima de −0,3, os 40 clientes se ligam por transitividade (*single linkage*) já na rodada 0.
- **Custo:** acurácia de 0,865, igual à do modelo global, contra 0,978 com os grupos certos.
- **O que o CFL faz:**
  - na rodada 19, isola {5,6} (`α_cross^max` ≈ −0,25);
  - na rodada 23, isola {7,8,9} (seed 0) ou {3,4} (seed 1), com `α_cross^max` ≈ −0,33;
  - sempre corta grupos inteiros, nunca clientes do mesmo grupo;
  - em 40 rodadas, não chega aos 4 grupos: sobra um cluster misto ({0,1,2}+{3,4} ou {0,1,2}+{7,8,9}).
- **As partes voltam?** Sim, uma vez por seed na variante sem memória (rodada 24), porque o cosseno entre os centros das partes (−0,27 e −0,21) fica acima de `τ = −0.3`.
- **O novo modelo global não basta aqui.** Na âncora treinada os cossenos entre grupos continuam negativos (−0,17 a −0,48), mas o `τ` também é negativo, e na seed 0 as partes voltaram mesmo com `reanchor` (cosseno −0,29 > −0,30).
- **Acurácia na rodada 39, seed 0 / seed 1:**

| `nosplit` | `none` | `reanchor` | `cannot_link` |
|---|---|---|---|
| 0,866 / 0,864 | 0,935 / 0,929 | 0,935 / 0,955 | 0,959 / 0,955 |

### Rotação (`τ = 0.25`)

- **Como o StoCFL erra, em dois passos:**
  1. **Rodada 0, transitividade:** 0° e 180° são as rotações mais parecidas (ponte de 0,288), seguidas de 90° e 270° (0,273). As duas pontes passam de 0,25, e formam-se dois clusters mistos.
  2. **Rodada 1, atração do centro:** nenhum cliente de um cluster misto tem cosseno acima de 0,25 com um do outro (o maior é 0,226). Mesmo assim, os centros dos dois clusters têm cosseno 0,30. Um cluster espalhado tem centro de norma pequena, o que amplifica o cosseno (seção 3.3 da hipótese). Os dois se fundem.
- **Custo:** acurácia de 0,655, igual à do global, contra 0,894 com os grupos certos.
- **O que o CFL faz:** na rodada 20, corta {0°, 90°} \| {180°, 270°} (seed 0) ou {270°} \| resto (seed 1), com `α_cross^max` ≈ −0,14. O corte não segue o encadeamento do `Ψ`, que tinha juntado 0° com 180°.
- **As partes voltam?** Sim, sempre, na variante sem memória. O cosseno entre os centros delas (0,37 e 0,29) fica acima de 0,25, e como a fusão acontece antes do treino, as partes nunca treinam separadas: 20 divisões, 19 voltas e acurácia idêntica à do StoCFL sozinho.
- **O novo modelo global resolve aqui.** Na âncora treinada, os cossenos entre rotações ficam negativos (−0,09 a −0,24), abaixo de `τ = 0.25`, e as partes não voltam. O CFL continua dividindo (rodadas 31, ou 27 e 35) até os 4 grupos certos. O resultado é idêntico ao do *cannot-link*.
- **Acurácia na rodada 39, seed 0 / seed 1:**

| `nosplit` | `none` | `reanchor` | `cannot_link` |
|---|---|---|---|
| 0,657 / 0,653 | 0,657 / 0,653 | 0,861 / 0,855 | 0,861 / 0,855 |

### O que o cenário mostra

- O CFL separa grupos que o StoCFL fundiu, e a acurácia sobe muito.
- Sem memória, as partes voltam sempre que o cosseno entre os centros delas, no `Ψ` em uso, passa de `τ`.
- O novo modelo global só funciona como memória quando a reancoragem leva esses cossenos para o outro lado de `τ`. Na rotação, eles trocaram de sinal e o `τ` era positivo. Nos grupos de classes, eles já eram negativos e o `τ` também.
- O *cannot-link* funcionou nos dois casos.

## 3. Um encadeamento

**O que é.** O `τ` fica logo abaixo da janela. Só o par de grupos mais parecido se funde, e os outros dois ficam certos. É o exemplo da proposta (A~B, B~C, mas A≁C), num caso pequeno e controlado.

### Grupos de classes (`τ = −0.22`)

- **Como o StoCFL erra:** {3,4} e {5,6} são os grupos mais parecidos (ponte de −0,19) e se fundem na rodada 0. {0,1,2} e {7,8,9} ficam sozinhos e certos.
- **Custo:** acurácia de 0,955, contra 0,978 no controle.
- **Peculiaridade: o CFL nunca é consultado.** Todos os cossenos entre clientes de {3,4} e de {5,6} ficam entre −0,22 e −0,19, acima de `τ`. Nenhum par conta como incompatível, e o pré-filtro não dispara. As quatro variantes deram resultados idênticos.
- **Leitura:** pelo `Ψ`, essa fusão é "legítima" (todos os pares passam de `τ`), embora junte grupos de classes diferentes. O pré-filtro baseado em par incompatível não vê esse erro.

### Rotação (`τ = 0.28` na seed 0; `0.26` na seed 1)

- **Por que o `τ` muda com a seed:** a ponte mais forte depende da partição dos dados. Na seed 0, ela liga 0° e 180° (0,288, contra 0,273 da segunda); na seed 1, liga 90° e 270° (0,261, contra 0,258). O `τ` fica entre a ponte mais forte e a segunda, para só um par se encadear.
- **Como o StoCFL erra:** o par se funde na rodada 0, por transitividade, e os outros dois grupos ficam certos.
- **Custo:** acurácia de 0,835 no total; os clientes do par caem para 0,775.
- **O que o CFL faz:** na rodada 19, corta o par exatamente entre as duas rotações, com `α_cross^max` ≈ −0,67. As atualizações das duas metades apontam em direções quase opostas.
- **As partes voltam?** Não, em nenhuma variante. O cosseno entre os centros das duas rotações no `Ψ` inicial (0,263 e 0,243) fica abaixo de `τ`, então nem a variante sem memória as junta de novo. As três variantes dão o mesmo resultado: acurácia de 0,890 / 0,891, e de 0,886 / 0,887 nos clientes do par, perto do teto de 0,894.

### O que o cenário mostra

- **Quando a fusão errada vem só da transitividade e os centros ficam abaixo de `τ`,** uma divisão basta, sem memória (rotação).
- **Quando todos os pares passam de `τ`,** o encadeamento não é visível pelo `Ψ`, e a ideia de checar só clusters com par incompatível deixa o erro passar (grupos de classes). Para pegar esse caso, seria preciso olhar todos os clusters com o critério do CFL, sem o pré-filtro.

## 4. Controle

**O que é.** O `τ` fica no meio da janela, e o StoCFL acerta os 4 grupos sozinho. O cenário serve para conferir que a divisão não estraga o que já está certo.

| Partição | `τ` | Acurácia (rodada 39) |
|---|---|---|
| Grupos de classes | 0.5 | 0,978 |
| Rotação | 0.6 | 0,894 / 0,895 |

- O pré-filtro nunca dispara, porque todo par de clientes do mesmo grupo tem cosseno de `Ψ` de 0,96 ou mais, acima de `τ`. O CFL não é consultado.
- A variante sem memória deu a mesma partição e as mesmas acurácias da execução sem divisão, rodada a rodada. As outras variantes não foram rodadas, porque seriam iguais por construção.
- O controle é também o teto de acurácia dos outros dois cenários.

## 5. Resumo

| | Tudo fundido | Um encadeamento | Controle |
|---|---|---|---|
| `τ` em relação à janela | Bem abaixo | Logo abaixo | No meio |
| Como o StoCFL erra | Todos os grupos num cluster: transitividade e, na rotação, atração do centro | Um par de grupos fundido, por transitividade | Não erra |
| O CFL divide? | Sim, grupos inteiros | Rotação: sim, uma vez e exata. Classes: não, o pré-filtro não dispara | Não, e não precisa |
| As partes voltam sem memória? | Sim | Rotação: não | — |
| O que impede a volta | *Cannot-link* nas duas partições; o novo modelo global só na rotação | Não é preciso (rotação) | — |
| Acurácia: sem divisão → melhor variante | Classes: 0,865 → 0,957. Rotação: 0,655 → 0,86 | Classes: 0,955 (sem mudança). Rotação: 0,835 → 0,89 | Classes: 0,978. Rotação: 0,894 |

**Limites:** `n = 40`, 2 seeds e 40 rodadas; `ε1` e `ε2` calibrados nas mesmas execuções; e `τ` escolhido de propósito fora da janela, para criar os erros. Nos grupos de classes, esse `τ` é negativo, longe dos valores usuais (0.5 a 0.85). Detalhes na seção 13.5 da hipótese.
