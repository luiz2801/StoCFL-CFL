# Diagrama simples: Clustered Federated Learning (CFL)

Esta página explica **o que o CFL faz, passo a passo, sem entrar no código**. Para ver as funções, os argumentos e os valores usados, consulte o [diagrama de atividades](diagrama-atividades-cfl.md) e o [diagrama de sequência](diagrama-sequencia-cfl.md).

## A ideia em poucas linhas

Vários **clientes** (por exemplo, celulares ou hospitais) querem treinar um modelo de inteligência artificial, mas **não podem compartilhar seus dados**. Cada um treina com os dados que tem e só envia ao servidor o *quanto o modelo mudou*, nunca os dados.

O problema é que os clientes nem sempre são parecidos: alguns têm dados de um tipo, outros de outro. Um único modelo para todos acaba servindo mal a todos. O CFL resolve isso **começando com todos juntos e separando em grupos só quando fica claro que eles querem coisas diferentes**.

## Os passos

```mermaid
flowchart TD
    classDef prep fill:#eef2f7,stroke:#5b7083,color:#16232a
    classDef rodada fill:#e1effd,stroke:#2e6fb7,color:#16232a
    classDef decisao fill:#ffffff,stroke:#5b7083,color:#16232a
    classDef sep fill:#d6efeb,stroke:#09766e,stroke-width:2px,color:#16232a
    classDef fim fill:#16232a,stroke:#16232a,color:#ffffff

    Ini(("Início")):::fim
    A["1. Os dados são repartidos entre os clientes,<br/>de forma desigual e com dois tipos diferentes de dados"]:::prep
    B["2. Todos os clientes começam no mesmo grupo<br/>e com o mesmo modelo"]:::prep

    C["3. Cada cliente treina o modelo um pouco,<br/>com os seus próprios dados"]:::rodada
    D["4. Cada cliente anota apenas a mudança que o treino causou,<br/>e o modelo volta ao que era antes"]:::rodada
    E["5. O servidor compara as mudanças:<br/>quais clientes estão puxando o modelo na mesma direção?"]:::rodada

    F{"6. Dentro de um grupo, as mudanças se anulam<br/>(uns puxam para um lado, outros para o oposto)?"}:::decisao
    G["7. O grupo é dividido em dois,<br/>juntando os clientes que puxam na mesma direção"]:::sep
    H["8. Cada grupo mantém o seu modelo,<br/>aplicando a média das mudanças dos seus clientes"]:::rodada
    I["9. Mede-se o quanto o modelo de cada cliente acerta"]:::rodada

    J{"10. Já foram feitas<br/>todas as rodadas?"}:::decisao
    K["11. Compara-se, para cada cliente, o modelo geral<br/>com o modelo do seu grupo e fica o que acerta mais"]:::prep
    Fim(("Fim")):::fim

    Ini --> A --> B --> C --> D --> E --> F
    F -->|"sim"| G --> H
    F -->|"não"| H
    H --> I --> J
    J -->|"não, nova rodada"| C
    J -->|"sim"| K --> Fim
```

Os passos 3 a 10 formam uma **rodada**. O experimento repete a rodada 80 vezes. Só o passo 7, em verde, altera os grupos.

## O passo mais importante: quando dividir um grupo

O passo 6 é o coração do algoritmo. Ele só divide um grupo quando duas coisas acontecem ao mesmo tempo:

1. **A média das mudanças é quase zero.** Isso quer dizer que o grupo está num impasse: o modelo conjunto não sai do lugar.
2. **Mesmo assim, cada cliente quer mudar muito o modelo.** Isso quer dizer que o impasse não é por falta de coisa a aprender, e sim porque uns puxam para um lado e outros para o oposto.

Esse é o sinal de que o grupo mistura clientes diferentes. Então o servidor separa os clientes em dois lados e confere se os dois lados são mesmo diferentes entre si. Se não forem, o grupo fica como está, e o teste se repete na rodada seguinte.

## Palavras que aparecem nos diagramas técnicos

| Termo | O que significa aqui |
|---|---|
| Cliente | Quem tem os dados e treina o modelo. Aqui são 10, simulados no mesmo computador. |
| Servidor | Quem junta as informações dos clientes. Nunca vê os dados. |
| Grupo (*cluster*) | Conjunto de clientes parecidos, que compartilham um modelo. |
| Rodada | Um ciclo completo de treinar, comparar, dividir e medir. |
| Mudança (`dW`) | A diferença entre o modelo depois e antes do treino do cliente. |
| Similaridade por cosseno | Medida de quanto duas mudanças apontam na mesma direção. Vale 1 se forem iguais e −1 se forem opostas. |
