# Backlog

Trabalho aprovado para mais tarde, sem data. Cada item diz o que o artigo descreve, o que falta no código e o que precisa ser resolvido antes de começar. Ao concluir um item, remova-o daqui e atualize o [guia](guia.md).

## CFL: árvore de parâmetros e clientes novos

- **Artigo:** seção IV-C e Algoritmo 4. Durante o CFL, o servidor mantém uma árvore em que cada nó guarda um cluster e o modelo dele, e cada aresta guarda as atualizações pré-divisão dos clientes do filho. Um cliente novo desce a árvore pelo ramo mais similar.
- **Hoje:** `server.model_cache` é uma lista plana de `(ids, pesos, acurácias)`, sem atualizações pré-divisão e sem forma de atribuir um cliente novo.
- **Antes de começar:** o pseudocódigo impresso do Alg. 4 tem índices inconsistentes (`v0`/`v1` num lugar, `v1`/`v2` em outro), então a leitura precisa ser fixada. Nenhum cenário do notebook tem cliente novo, então é preciso criar um para testar.

## StoCFL: inferência de clientes novos

- **Artigo:** seção 4, com avaliação na seção 5.4 e na Tabela 5. O cliente novo envia `Ψ(D̂)`. O servidor calcula o maior cosseno com os centros dos clusters: se for `≥ τ`, atribui o cliente a esse cluster; senão, cria um cluster novo com o modelo do mais próximo.
- **Hoje:** não existe. Todos os clientes participam desde o início.
- **Antes de começar:** o teste exige separar 30% dos clientes, como na seção 5.4. A inferência cria um cluster sem passar pelas fusões, o que quebra a invariante 5 da seção 4.5 do guia, então ela precisa ser revista.

## Organizar o projeto inteiro: o que sobrou

- **Pedido (usuário, 2026-11-23):** o projeto está confuso demais para qualquer pessoa entendê-lo. É preciso organizá-lo antes de crescer mais.
- **Feito na D-103 (2026-11-25):** o código sem uso foi apagado (MimiC, ISODATA, o StoCFL legado), o StoCFL, o CFL e o tardio viraram um pacote só (`projetos/StoCFL/`, com um pipeline), os nomes e os comentários ficaram em português e os caminhos de dados e logs foram centralizados em `caminhos.py`.
- **Feito na D-140 (2026-12-05):** o `docs/` foi organizado por tipo de documento (`artigos/`, `estudos/`, `planos/`, `operacao/`, `paginas/`), com o índice em `docs/README.md`.
- **Ainda não feito:**
  - Os orquestradores e os vigias em `projetos/algoritmos/logs/orquestracao-dir/` ainda chamam `StoCFL-FCC+CFL-split.py`, que não existe mais: servem de registro das simulações que já terminaram, e as próximas precisam apontar para `pipelines/executar_pipeline.py`. As cópias do script nas máquinas remotas também continuam as antigas.
  - O `guia.md` (1.400 linhas) mistura o código, a teoria dos artigos e o histórico datado das verificações; vale separar.
- **Antes de começar:** perguntar ao usuário o que mais atrapalha (política 4). Não mexer em nada enquanto houver simulação rodando, porque os orquestradores e vigias usam caminhos fixos em `logs/` e em `projetos/algoritmos/`.
