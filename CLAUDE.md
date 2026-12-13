# CLAUDE.md

Instruções para o Claude Code neste repositório. Valem para a raiz e para todos os subprojetos em `projetos/`.

## Políticas obrigatórias

### 1. Consultar a documentação antes de alterar algo

Antes de editar qualquer arquivo de código, configuração ou documentação, leia a documentação relevante:

- O `README.md` da raiz e o `README.md` do subprojeto afetado.
- O [guia técnico](docs/guia.md), nas seções que descrevem a função, o módulo ou o fluxo que será alterado. Os bugs conhecidos (seções 3.7 e 4.12) devem ser lidos antes de mexer no CFL ou no StoCFL.
- Os diagramas do algoritmo afetado. Cada algoritmo do CFL e do StoCFL tem dois tipos: o **técnico** (atividades e sequência), que descreve o fluxo e a troca de mensagens do código, com funções e argumentos, e o **simples**, que mostra só os passos do processo para quem não conhece o código (D-069):
  - CFL: [diagrama-atividades-cfl.md](projetos/clustered-federated-learning/diagrama-atividades-cfl.md), [diagrama-sequencia-cfl.md](projetos/clustered-federated-learning/diagrama-sequencia-cfl.md) e o simples, [diagrama-simples-cfl.md](projetos/clustered-federated-learning/diagrama-simples-cfl.md)
  - StoCFL, CFL isolado e StoCFL + CFL tardio (`projetos/StoCFL/`): [diagrama-atividades-stocfl.md](projetos/StoCFL/diagrama-atividades-stocfl.md), [diagrama-sequencia-stocfl.md](projetos/StoCFL/diagrama-sequencia-stocfl.md) e o simples, [diagrama-simples-stocfl.md](projetos/StoCFL/diagrama-simples-stocfl.md) (valem para os três cenários do pipeline: StoCFL, CFL e StoCFL + CFL tardio)
- O README de [docs/](docs/README.md) e de [projetos/](projetos/README.md), quando a mudança afetar a organização do repositório.

Se o código e um diagrama divergirem, a divergência deve ser apontada antes de qualquer alteração.

Se a documentação estiver em conflito com o código, diga isso explicitamente antes de alterar o código e registre a divergência no guia.

### 2. Atualizar a documentação assim que uma nova implementação for feita

Toda implementação nova (função, módulo, script, flag de CLI, notebook, dependência, correção de bug ou mudança de comportamento) deve ser refletida na documentação na mesma tarefa, sem esperar um pedido separado. Isso inclui:

- Atualizar o [guia técnico](docs/guia.md) quando a mudança afetar funções, fluxo de execução, variáveis, bugs conhecidos, como rodar ou a correspondência entre código e artigo.
- Atualizar o `README.md` do subprojeto e, se necessário, o `README.md` da raiz (tabela de projetos, situação, ambiente).
- Atualizar os diagramas de atividades e de sequência do algoritmo afetado, e o diagrama simples do CFL e do StoCFL, quando o fluxo, as etapas, as trocas de mensagem ou as decisões mudarem. O diagrama simples não cita funções nem argumentos, então só muda se um passo do processo mudar. Os diagramas são arquivos Mermaid, então confira a sintaxe depois de editar.
- Remover ou corrigir a documentação que ficou obsoleta por causa da mudança. Não deixe duas descrições contraditórias.
- Quando um bug listado em "bugs conhecidos" for corrigido, atualize ou remova a entrada correspondente e a linha de situação no README da raiz.

Uma tarefa só está concluída depois que a documentação foi atualizada.

### 3. Relatar o que foi feito na documentação

Na mensagem final, diga quais arquivos de documentação foram lidos antes da mudança e quais foram atualizados depois dela.

### 4. Perguntar antes de decidir

Quando uma decisão precisar ser tomada, pergunte ao usuário antes de implementar. Isso vale para escolhas de design, de biblioteca, de estrutura de arquivos, de comportamento do algoritmo, de versão de dependência e para qualquer caso que o pedido não cubra. Use a ferramenta de pergunta com as opções possíveis, marcando a recomendada.

Só decida sozinho quando a escolha for trivial e reversível e não afetar o comportamento dos algoritmos, e então diga na mensagem final que a escolha foi feita.

### 5. Registrar cada decisão em `docs/decisoes.md`

Toda decisão tomada, seja pelo usuário em resposta a uma pergunta, seja por você em um caso trivial, deve ser registrada em [docs/decisoes.md](docs/decisoes.md) no mesmo momento. O registro inclui:

- A decisão tomada e quem a tomou.
- O contexto e o motivo.
- As alternativas consideradas, inclusive as que foram descartadas, com o motivo de cada descarte.
- A data.

Não apague decisões antigas. Se uma decisão for revista, registre a nova decisão e marque a anterior como substituída.

### 6. Fazer commits atômicos ao concluir cada tarefa

Ao terminar uma tarefa que alterou arquivos, faça os commits no repositório da raiz sem esperar um pedido separado. Isso vale para código, documentação e configuração.

- **Atômico:** cada commit contém uma única mudança lógica que pode ser entendida e revertida sozinha. Não misture mudanças sem relação, e separe, por exemplo, uma correção de bug, uma nova funcionalidade e uma reorganização de arquivos.
- **Código e documentação juntos:** a mudança e a atualização da documentação que ela exige (política 2) e o registro em `docs/decisoes.md` (política 5) entram no mesmo commit, para que cada commit deixe o repositório consistente.
- **Mensagem:** em português, com título curto no imperativo e um corpo que explique o quê e por quê. Termine com a linha de coautoria indicada pelo ambiente.
- **Antes de commitar:** rode `git status` e `git diff`. Adicione os arquivos por nome, não use `git add -A`, e não commite alterações que você não fez sem antes perguntar ao usuário. Não commite saídas de execução, como o output de células de notebook com erro, nem o `.venv/`.
- **Limites:** o commit é local. **Não faça `git push`**, não reescreva o histórico (`reset`, `rebase`, `amend`, `push --force`) e não descarte alterações (`checkout`, `restore`, `clean`) sem pedido do usuário.
- **Relato:** na mensagem final (política 3), liste os commits criados.

### 7. Deixar os resultados das simulações num JSON e apagar os logs

Todo notebook de simulação (o que roda os algoritmos e plota os resultados) deve plotar a partir de um **JSON**, e não dos logs das execuções. Os logs são grandes (o `psi.pkl` das execuções antigas do StoCFL tinha ~1,5 GB; o pipeline atual não o grava, mas os logs de uma grade grande ainda somam dezenas de GB): eles servem para rodar a simulação, e o que importa fica no JSON.

- **Logs durante a simulação:** a simulação grava os logs normalmente, e o JSON é gerado a partir deles ao fim.
- **JSON com o que é relevante:** os parâmetros de cada execução, as métricas finais e por rodada, os dados brutos de que elas saem (por exemplo, a partição de cada rodada, os clientes sorteados e indisponíveis e os cossenos) e as tabelas de resumo. Isso basta para replotar e recalcular as métricas sem os logs. Confira também a saída padrão e os arquivos auxiliares de cada execução, não só o log principal: o que importar e existir só neles tem de entrar no JSON antes de apagar. O JSON é estrito (sem `NaN`), compactado com gzip (nível 9, sem data no cabeçalho) e gravado num arquivo temporário que depois é renomeado. Fica em `logs/` do subprojeto (por exemplo `projetos/algoritmos/logs/resultados-<nome>.json.gz`), e o notebook lê e grava direto o arquivo compactado.
- **O notebook consulta o JSON:** um parâmetro (`DADOS_JSON`) faz o notebook carregar o JSON no lugar dos logs, conferir que os parâmetros batem, não rodar nada e não regravar o JSON. Quando faltarem os logs e o JSON já tiver os resultados, o notebook deve parar com um aviso, em vez de relançar a simulação.
- **Verificar antes de apagar:** o notebook em modo JSON tem de gerar os mesmos gráficos e tabelas que o modo com logs, e o JSON tem de ser consistente com os logs (por exemplo, recalculando as métricas a partir dos dados brutos).
- **Apagar os logs:** terminada a verificação, apague os logs **daquela** simulação, sem esperar um pedido separado. Liste antes os caminhos e confira que cada um consta no JSON. Não apague logs de outras simulações nem os dados de entrada (`datasets/`) sem pedido do usuário.
- **Sem cópia no repositório:** o JSON **não** é versionado. Ele fica só em `logs/`, que o git ignora, e depois de apagar os logs é a única cópia dos resultados. Os JSONs antigos em `docs/resultados/` ficam onde estão, mas nenhum novo vai para lá (D-054). **Exceção (D-131):** os 4 JSONs do notebook `memoria-d121.ipynb` (D-121, D-124, D-127 e D-128) têm uma cópia versionada em `projetos/algoritmos/logs/`, recompactada em `.json.xz` (`xz -9e`), liberada no `.gitignore` arquivo por arquivo, para plotar o notebook em outro computador. Os `.json.gz` continuam fora do git. **Cópia numa release (D-144):** os JSONs de resultados também estão em `.json.xz` na release `resultados-2026-12-13` do GitHub, fora do histórico do git. Um JSON novo ou regravado só vai para a release a pedido do usuário.
- **Relato:** na mensagem final (política 3), diga quais logs foram apagados e quanto espaço foi liberado.

### 8. Rodar as simulações independentes da sessão

Toda simulação, e todo teste que leve mais que alguns minutos, deve continuar, se recuperar e terminar mesmo que a sessão do Claude Code acabe (D-077).

- **Processos fora da sessão:** lance com `setsid` e `nohup`, com a entrada em `/dev/null` e a saída num arquivo. Nas máquinas remotas, lance com `setsid nohup` e grave o código de saída num `.rc`, para que o término possa ser conferido depois.
- **Vigia no `cron`:** um script chamado pelo `cron` (e no `@reboot`, para simulações longas) relança o orquestrador se ele cair, sob `flock`, e faz no fim o que estiver previsto, como gerar o JSON ou o relatório. Ao terminar, ele se retira do `crontab`.
- **Nada no scratchpad:** scripts, registros, estado e saídas ficam em `logs/` do subprojeto, nunca no scratchpad da sessão. O orquestrador retoma do registro: adota as execuções que já estão rodando e não refaz as que terminaram.
- **Monitores da sessão só como extra:** tarefas em segundo plano ou monitores da sessão podem acompanhar e avisar, mas não substituem o vigia do `cron`.
- **Irreversível com o usuário:** apagar logs (política 7), commits (política 6) e mudanças na documentação continuam numa sessão com o usuário, e não no vigia.

### 9. Manter as simulações em várias máquinas determinísticas

Uma simulação distribuída por várias máquinas tem de dar o mesmo resultado quando é repetida (D-078). GPUs, drivers e versões do torch diferentes não dão resultados idênticos bit a bit, e a mesma configuração se separa entre máquinas depois de algumas rodadas (D-076). Por isso:

- **Máquina fixa por job:** antes de rodar, cada job recebe uma máquina, por uma regra determinística (por exemplo, por seed ou por uma lista), e não pela ordem em que as máquinas ficam livres. A máquina é registrada com o resultado, no registro do orquestrador e no JSON (política 7).
- **Repetir na mesma máquina:** para repetir ou retomar um job, rode-o na máquina registrada, com o mesmo ambiente.
- **Substituta fixa:** se o job não couber na máquina, por exemplo por falta de memória, ele vai para uma máquina substituta também definida antes e registrada, sem novas tentativas na primeira.
- **Ambiente registrado:** a GPU, o driver e as versões do Python e do torch de cada máquina ficam na página [Máquinas das simulações](https://claude.ai/artifact/VVMQLAijEnj9ekFLEXnvJJ), cuja fonte é [docs/paginas/maquinas.html](docs/paginas/maquinas.html). Atualize a página e a fonte quando uma máquina entrar, sair ou mudar de ambiente.

## Estrutura de referência

- `docs/`: índice em `docs/README.md`. O guia técnico (`guia.md`), as decisões (`decisoes.md`) e o backlog ficam no topo; os artigos (PDF), os estudos, os planos, a operação e as páginas HTML ficam em subpastas por tipo (D-140).
- `docs/paginas/maquinas.html`: fonte da página das máquinas das simulações (política 9).
- `docs/resultados/`: resultados antigos das simulações em JSON compactado. Desde a D-054, os JSONs novos ficam só em `logs/` do subprojeto (política 7).
- `projetos/clustered-federated-learning/`: CFL (notebook Jupyter).
- `projetos/StoCFL/`: StoCFL, CFL e StoCFL + CFL tardio (pacote `stocfl/` e `pipelines/executar_pipeline.py --cenario ...`, FedLab), com os diagramas do StoCFL e os testes (D-103).
- `projetos/algoritmos/`: dados (`datasets/`), logs e notebooks dos estudos, sem código. Os notebooks ficam em `projetos/algoritmos/notebooks/`, por tema, e as cópias executadas em `projetos/algoritmos/logs/notebooks-executados/` (D-085). A cópia executada do `memoria-d121.ipynb` também é versionada, em `projetos/algoritmos/notebooks/executados/` (D-130).

O repositório git é **um só, na raiz** (`cfl_stocfl/`). Os subprojetos não têm `.git` próprio: o histórico original deles foi removido (D-008 em [docs/decisoes.md](docs/decisoes.md)). Commits e `git status` valem para o repositório inteiro, inclusive `docs/` e `projetos/`. A branch é `main` e não há remote configurado.
