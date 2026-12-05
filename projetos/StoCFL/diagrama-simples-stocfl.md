# Diagrama simples: StoCFL

Esta página explica **o que o StoCFL faz, passo a passo, sem entrar no código**. Para ver as funções, os argumentos e as flags, consulte o [diagrama de atividades](diagrama-atividades-stocfl.md) e o [diagrama de sequência](diagrama-sequencia-stocfl.md).

## A ideia em poucas linhas

Vários **clientes** (por exemplo, celulares ou hospitais) querem treinar um modelo de inteligência artificial sem compartilhar seus dados. Como os dados de cada um são diferentes, um modelo só serve mal a todos. A solução é agrupar os clientes parecidos e dar a cada grupo o seu modelo.

O StoCFL faz o contrário do [CFL](../clustered-federated-learning/diagrama-simples-cfl.md): **começa com cada cliente sozinho e vai juntando os que são parecidos**. Também aceita que **só alguns clientes participem a cada rodada**, como acontece na vida real, em que muitos estão desligados ou sem conexão.

## Os passos

```mermaid
flowchart TD
    classDef prep fill:#eef2f7,stroke:#5b7083,color:#16232a
    classDef rodada fill:#e1effd,stroke:#2e6fb7,color:#16232a
    classDef cli fill:#fff1d6,stroke:#b9770e,color:#16232a
    classDef decisao fill:#ffffff,stroke:#5b7083,color:#16232a
    classDef uniao fill:#d6efeb,stroke:#09766e,stroke-width:2px,color:#16232a
    classDef fim fill:#16232a,stroke:#16232a,color:#ffffff

    Ini(("Início")):::fim
    A["1. Os dados são repartidos entre os clientes,<br/>de forma que cada um tenha dados diferentes<br/>(e, se pedido, quantidades diferentes)"]:::prep
    B["2. Cada cliente começa sozinho, num grupo só dele"]:::prep

    C["3. Sorteia-se uma parte dos clientes para participar da rodada<br/>(os que estiverem indisponíveis ficam de fora)"]:::rodada
    D["4. Cada cliente sorteado, na primeira vez,<br/>gera a sua impressão digital, que resume os seus dados"]:::cli
    E["5. O servidor calcula a impressão digital de cada grupo<br/>e compara os grupos dois a dois"]:::rodada
    F{"6. Algum par de grupos<br/>é muito parecido?"}:::decisao
    G["7. Os grupos parecidos são unidos num só.<br/>Uma união nunca é desfeita"]:::uniao

    H["8. Cada cliente sorteado treina duas vezes:<br/>o modelo do seu grupo e o modelo geral<br/>(com memória limitada, só com a parte dos seus dados que cabe nela)"]:::cli
    I["9. O servidor faz a média: atualiza o modelo de cada grupo<br/>e o modelo geral (se pedido, quem treinou com mais dados pesa mais)"]:::rodada
    J["10. Mede-se o quanto cada modelo acerta"]:::rodada

    K{"11. Já foram feitas<br/>todas as rodadas?"}:::decisao
    Fim(("Fim")):::fim

    Ini --> A --> B --> C --> D --> E --> F
    F -->|"sim"| G --> H
    F -->|"não"| H
    H --> I --> J --> K
    K -->|"não, nova rodada"| C
    K -->|"sim"| Fim
```

Os passos 3 a 11 formam uma **rodada**. Só o passo 7, em verde, altera os grupos.

## Como ler cada passo

- **Passo 3, sorteio.** Só participa quem foi sorteado e está disponível. Se um cliente "cai" (fica indisponível), ele mantém o seu grupo e volta depois, sem perder o que já foi calculado.
- **Passo 4, impressão digital.** É uma direção que mostra para onde o modelo inicial "quer ir" quando olha para os dados daquele cliente. Dois clientes com dados parecidos têm impressões digitais parecidas. Ela é calculada **uma única vez** por cliente, sem treinar.
- **Passos 5 a 7, união.** O servidor mede a semelhança entre as impressões digitais. Os pares mais parecidos são verificados primeiro, e só são unidos os que passam do limite de semelhança. Depois da primeira exceção, a rodada para de unir.
- **Passos 8 e 9, dois níveis de treino.** O modelo do grupo se adapta aos clientes parecidos, e o modelo geral aprende com todos. O modelo do grupo é mantido perto do geral, para não se afastar demais.
- **Memória limitada (opcional).** O cliente guarda todos os seus dados, mas só uma parte cabe na memória de cada vez (por exemplo, 260 KiB, que são 339 imagens do MNIST). Em cada rodada, ele sorteia uma parte que caiba e treina os dois modelos só com ela; na rodada seguinte, sorteia outra. A memória é o único limite: o resto (tempo, armazenamento) é à vontade. A impressão digital pode ser calculada com todos os dados, um pedaço por vez, ou só com a parte sorteada. Nesse modo, a média do passo 9 dá mais peso a quem treinou com mais imagens.
- **Passo 10, avaliação.** Cada grupo é testado com dados do tipo que ele representa, e o modelo geral é testado nos mesmos dados, para comparar.
- **Rodada vazia.** Se ninguém estiver disponível, a rodada passa sem treino nem alterações.

## Os três cenários do projeto: dividir grupos também

O projeto roda **três cenários** (`--cenario`), todos com o fluxo acima. O que muda é se, e quando, o CFL pode dividir um grupo:

- **StoCFL** (`stocfl`): só o fluxo acima. Os grupos só se unem.
- **StoCFL + CFL tardio** (`stocfl_cfl_tardio`): o StoCFL agrupa sozinho nas primeiras rodadas (20, na D-098). Depois disso, como o StoCFL só une e uma união errada fica para sempre, os grupos em que os clientes parecem divergir passam, depois do treino, pelo teste do CFL (passo 6 do [diagrama simples do CFL](../clustered-federated-learning/diagrama-simples-cfl.md)) e podem ser divididos de volta. É a [hipótese](../../docs/estudos/hipotese-stocfl-divisao-cfl.md) de dividir os grupos encadeados.
- **CFL** (`cfl`): só o CFL, para comparar. Todos os clientes começam num grupo único, nenhum grupo é unido, e o teste do CFL decide sozinho quando dividir.

## Palavras que aparecem nos diagramas técnicos

| Termo | O que significa aqui |
|---|---|
| Cliente | Quem tem os dados e treina o modelo. Os dados nunca saem dele. |
| Servidor | Quem agrupa os clientes e faz as médias dos modelos. |
| Grupo (*cluster*) | Conjunto de clientes parecidos, que compartilham um modelo. |
| Rodada | Um ciclo completo de sortear, agrupar, treinar e medir. |
| Impressão digital (`psi`) | Resumo dos dados do cliente: o gradiente normalizado da perda no modelo inicial. |
| Similaridade por cosseno | Mede quanto duas direções apontam para o mesmo lado. Vale 1 se forem iguais e −1 se forem opostas. |
| Limite de união (`tau`) | Semelhança mínima para unir dois grupos. |
| FedAvg | Média dos modelos dos clientes, que gera o novo modelo. |
| Dropout | Cliente que fica indisponível por algumas rodadas e depois volta. |
