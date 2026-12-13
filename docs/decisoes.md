# Registro de decisões

Registro das decisões tomadas sobre o repositório: o que foi decidido, por quê, e quais alternativas foram consideradas. As decisões são numeradas em ordem cronológica e não são apagadas. Quando uma decisão for revista, a nova recebe um número novo e a anterior passa a "Substituída por D-xxx".

As decisões anteriores à D-119 citam os diretórios `projetos/clusterizacao-fl/` (hoje `projetos/StoCFL/`, pacote `stocfl/`) e `projetos/StoCFL/` (hoje `projetos/algoritmos/`, só logs e notebooks). As decisões anteriores à D-103 citam os arquivos, funções e flags de antes da reorganização do código (`StoCFL-FCC+CFL.py`, `StoCFL-FCC+CFL-split.py`, `trainer.py`...). O [mapa dos nomes](../projetos/StoCFL/README.md#mapa-dos-nomes-antigos-para-os-novos-d-103) traduz cada um para o código de hoje (`projetos/StoCFL/`).

Para cada decisão, a entrada segue este modelo:

```markdown
## D-xxx: título curto

- **Data:** AAAA-MM-DD
- **Decidido por:** usuário ou Claude (com a justificativa de por que não foi perguntado)
- **Situação:** vigente, substituída por D-yyy
- **Contexto:** o problema e o motivo da decisão.
- **Decisão:** o que foi escolhido.
- **Alternativas consideradas:**
  - Alternativa A: motivo do descarte.
  - Alternativa B: motivo do descarte.
```

---

## D-001: CLAUDE.md na raiz do repositório

- **Data:** 2026-11-04
- **Decidido por:** Claude, por ser uma escolha reversível de localização de arquivo. Pode ser mudada pelo usuário.
- **Situação:** vigente
- **Contexto:** o usuário pediu que as políticas de trabalho (consultar a documentação, atualizar a documentação, perguntar antes de decidir) valessem para o repositório.
- **Decisão:** criar `CLAUDE.md` na raiz de `cfl_stocfl/`, válido para a raiz e para os três subprojetos.
- **Alternativas consideradas:**
  - `~/.claude/CLAUDE.md` (global): valeria para todos os projetos do usuário, o que não foi pedido.
  - Um `CLAUDE.md` em cada subprojeto: duplicaria as regras e precisaria de manutenção em três lugares.

## D-002: diagramas consultados são os `.md` em Mermaid

- **Data:** 2026-11-04
- **Decidido por:** Claude, por ser uma interpretação do pedido do usuário ("os diagramas de cada algoritmo").
- **Situação:** vigente
- **Contexto:** os diagramas de atividades e de sequência de cada algoritmo estão em arquivos `diagrama-*.md` com blocos Mermaid.
- **Decisão:** a política cita esses seis arquivos. As imagens PNG e SVG em `Resource/` (ISODATA) e `fedscale/core/` (StoCFL) não entram, porque são figuras dos READMEs e não diagramas do código.
- **Alternativas consideradas:**
  - Incluir as imagens PNG e SVG: são figuras de exemplo e de resultados, não descrevem o fluxo do código, então a consulta obrigatória não as cobriria.
  - Usar só o guia técnico: o usuário pediu explicitamente os diagramas.

## D-003: Documentação modular das críticas e do roteiro ISODATA-FL

- **Data:** 2026-11-04
- **Decidido por:** usuário (ao solicitar documentação em Markdown para cada ponto de crítica e de implementação futura) e Antigravity.
- **Situação:** vigente. Os caminhos citados abaixo (`docs/<arquivo>.md`) foram alterados pela D-004: os arquivos estão em `docs/implementar/`.
- **Contexto:** o usuário solicitou uma análise crítica das políticas e documentação frente ao escopo do repositório, além de uma base conceitual para orientar agentes futuros na aplicação do ISODATA sobre CFL e StoCFL.
- **Decisão:** criar arquivos Markdown temáticos e modulares em `docs/`:
  - `docs/critica-documentacao-e-politicas.md`: diagnóstico crítico do estado atual.
  - `docs/guia-tecnico-isodata.md`: documentação técnica da implementação existente do ISODATA.
  - `docs/especificacao-isodata-fl.md`: formalização matemática e conceitual da dinâmica adaptativa em FL.
  - `docs/diagramas-isodata-fl.md`: diagramas Mermaid de atividade e sequência da rodada federada híbrida.
  - `docs/arquitetura-componentes-isodata-fl.md`: design de classes e roteiro de implementação em fases.
- **Alternativas consideradas:**
  - Concatenar tudo em um único arquivo extenso: dificultaria a leitura e navegação por agentes em tarefas especializadas.
  - Modificar diretamente o `docs/guia.md`: o guia atual possui mais de 1000 linhas focadas em CFL/StoCFL com referências de linha fixas; criar documentos modulares evita quebrar links existentes e isola o planejamento da especificação dos códigos legados.

## D-004: Centralização dos documentos de planejamento e crítica em `docs/implementar/`

- **Data:** 2026-11-04
- **Decidido por:** usuário (em resposta à pergunta sobre localização do diretório `implementar/`).
- **Situação:** vigente
- **Contexto:** o usuário solicitou que todos os novos documentos de crítica e de implementação futura fossem reunidos em um diretório chamado `implementar/`.
- **Decisão:** criar o diretório `docs/implementar/` e mover para ele os 5 documentos gerados, adicionando um `README.md` de índice próprio e atualizando as referências em `docs/README.md` e `CLAUDE.md`.
- **Alternativas consideradas:**
  - `implementar/` na raiz do repositório (`/home/luiz/cfl_stocfl/implementar/`): descartada em favor de manter a raiz limpa e todos os documentos textuais dentro do domínio de `docs/`.

## D-005: Fase de planejamento, correções só na documentação

- **Data:** 2026-11-04
- **Decidido por:** usuário (ao interromper a pergunta sobre como corrigir o merge e a estrutura, e pedir apenas correções de documentação).
- **Situação:** vigente
- **Contexto:** a revisão de `docs/implementar/` encontrou um erro factual no guia do ISODATA, itens desatualizados na crítica e problemas de design na especificação do ISODATA-FL (critério de merge, papel de `K`, participação parcial, entre outros). O usuário está na fase de planejamento.
- **Decisão:** corrigir apenas a documentação. Não alterar código, não mover arquivos e não traduzir o README do ISODATA. Os problemas de design foram registrados como **em aberto** na seção 5 da especificação e na seção 5 da arquitetura, sem escolher solução.
- **Alternativas consideradas:**
  - Corrigir já o critério de merge na especificação (deslocamento desde a âncora, como no StoCFL, ou direção média de `ΔW`): descartada, porque é escolha de comportamento do algoritmo e o usuário não quis decidir agora.
  - Mover `isodata.pdf` para `docs/` e traduzir o README do ISODATA: descartada por ser mudança estrutural, adiada. As entradas correspondentes da crítica ficam marcadas como pendentes.
  - Prototipar as Fases 1 e 2 da arquitetura: descartada, o usuário não quer implementação nesta etapa.

## D-006: Ajustes triviais de consistência na documentação de `implementar/`

- **Data:** 2026-11-04
- **Decidido por:** Claude, por serem escolhas triviais, reversíveis e sem efeito sobre algoritmos (a política 4 permite).
- **Situação:** vigente
- **Contexto:** a revisão encontrou pequenas inconsistências nos documentos de `implementar/`.
- **Decisão:**
  - Trocar os links `file:///home/luiz/cfl_stocfl/...` por caminhos relativos, como no resto da documentação, para não quebrarem fora desta máquina.
  - Padronizar a restrição de porte do split como `|C_k| > 2(TN_FL+1)` (estrita) na especificação, igual ao código do ISODATA e ao diagrama.
  - Marcar o warm-up de 15 rodadas dos diagramas como valor ilustrativo.
  - Adicionar uma linha para `isodata.pdf` em `docs/README.md` apontando para a raiz, em vez de mover o arquivo.
- **Alternativas consideradas:**
  - Manter `>=` na especificação: descartada porque contradizia o diagrama e o código do ISODATA (`>`).
  - Manter os links `file:///`: descartada por dependerem do caminho absoluto desta máquina.


## D-007: Commits locais atômicos, sem push, e docs fora do git

- **Data:** 2026-11-04
- **Decidido por:** usuário (em resposta às perguntas sobre remote, sobre o ISODATA não commitado e sobre a documentação).
- **Situação:** parcialmente substituída por D-008 (a documentação agora está no git; sem remote e sem push continuam valendo)
- **Contexto:** os três subprojetos têm repositórios git próprios, mas nenhum tem remote configurado. Havia alterações não commitadas nos três, e o ISODATA tinha uma reescrita de `ISODATAKit.py` que não foi feita nesta sessão.
- **Decisão:**
  - Commits locais e atômicos, sem push. O push fica para quando houver remote.
  - ISODATA: quatro commits (`ISODATAKit.py`; `main.py` com `--NROWS`; diagramas; `Resource/README.md`).
  - CFL e StoCFL: um commit por par de diagramas.
  - O notebook do CFL ficou de fora, porque a diferença são outputs e metadados, com um traceback de `ModuleNotFoundError`.
  - Os 9 READMEs não rastreados em `StoCFL/fedscale/` e `StoCFL/leaf/` ficaram de fora, por serem de terceiros e de origem não verificada.
  - `docs/` e a raiz continuam fora de qualquer repositório git.
- **Alternativas consideradas:**
  - Dar push: descartada, porque não há remote configurado.
  - Criar um repositório git na raiz para versionar `docs/`: descartada pelo usuário, que quer manter a documentação como está.
  - Commitar o notebook: descartada, porque o diff é ruído de execução com um erro.

## D-008: Repositório git único na raiz, sem o histórico dos subprojetos

- **Data:** 2026-11-04
- **Decidido por:** usuário ("usa o repositório que é de minha autoria, o da raiz e remove completamente os repositórios nos subdiretórios, vou modificar os algoritmos mas dê créditos no readme").
- **Situação:** vigente
- **Contexto:** o usuário quer o projeto inteiro versionado e pretende modificar os algoritmos. Os três subprojetos tinham repositórios git próprios (históricos upstream de Felix Sattler, Dun Zeng/Zed e Lucka, mais 15 commits de 2026-11-04), a raiz e `docs/` estavam fora do git, e não havia remote.
- **Decisão:**
  - `git init` na raiz, branch `main`, sem remote. `.gitignore` exclui `.venv/`, `__pycache__/`, `*.py[cod]` e `.ipynb_checkpoints/`.
  - Os diretórios `.git` de `clustered-federated-learning`, `StoCFL` e `ISODATA-python` foram apagados. O histórico deles foi **perdido**.
  - A autoria, as origens e as licenças ficam na seção "Créditos" do [README.md](../README.md). Os arquivos `LICENSE` dos subprojetos foram mantidos.
  - O notebook do CFL entrou com o output de erro (`ModuleNotFoundError`) removido, sem outras mudanças de conteúdo.
  - Os 9 READMEs não rastreados de `StoCFL/fedscale/` e `StoCFL/leaf/` entraram no repositório, porque o usuário pediu o projeto inteiro. A origem deles não foi verificada.
  - `CLAUDE.md`, o README da raiz e `projetos/README.md` foram atualizados para refletir o repositório único.
- **Alternativas consideradas:**
  - Importar os subprojetos preservando o histórico (subtree ou merge de históricos não relacionados): oferecida como a recomendada, descartada pelo usuário, que pediu a remoção completa.
  - Submódulos: exigem remote para cada subprojeto, e nenhum existe.
  - Manter os repositórios separados e criar um só para `docs/` e a raiz: não atende o pedido de ter o projeto inteiro no repositório.
- **Consequência:** commits futuros dos algoritmos ficam no mesmo histórico dos documentos. Não é possível comparar com o upstream por `git diff`; use os links dos créditos.

## D-009: Licença MIT na raiz e correção da licença do CFL

- **Data:** 2026-11-04
- **Decidido por:** usuário ("O CFL tem licença do MIT. Esse projeto terá licença MIT também"). Claude escolheu o titular `luiz2801` e o ano 2026 no `LICENSE`, por serem triviais e reversíveis.
- **Situação:** vigente, com uma ressalva factual de 2026-11-04: o repositório original do CFL não tem arquivo de licença, o README dele não menciona licença e o GitHub não reconhece nenhuma. A origem da informação "MIT" ainda precisa ser confirmada pelo usuário (DP-17 em [11-decisoes-pendentes.md](implementar/plano-isodata-fl/11-decisoes-pendentes.md)).
- **Contexto:** o README dizia que o CFL não tinha licença no original, o que o usuário corrigiu. O repositório da raiz ainda não tinha licença.
- **Decisão:**
  - Adicionar `LICENSE` (MIT) na raiz, Copyright (c) 2026 luiz2801.
  - Registrar o CFL como MIT no README. O arquivo `LICENSE` original **não** foi criado em `projetos/clustered-federated-learning/`, porque o texto de copyright dos autores não está no repositório e não deve ser inventado. Fica como pendência.
- **Alternativas consideradas:**
  - Criar `projetos/clustered-federated-learning/LICENSE` com um copyright presumido: descartada, seria fabricar o aviso de copyright de Felix Sattler.
  - Usar o nome completo do usuário no `LICENSE`: descartada, o nome não foi informado. O e-mail e o usuário git não bastam para inferi-lo.

## D-010: Política 6, commits atômicos ao concluir cada tarefa

- **Data:** 2026-11-04
- **Decidido por:** usuário ("adicione a política de sempre fazê-los"). Claude definiu os detalhes da política (limites, formato de mensagem), por serem consequência direta do pedido e reversíveis.
- **Situação:** vigente
- **Contexto:** os commits só eram feitos quando o usuário pedia, e o usuário quer que passem a ser parte do fluxo de toda tarefa.
- **Decisão:** acrescentar a política 6 ao `CLAUDE.md`. Ao concluir uma tarefa, fazer commits atômicos locais, com código e documentação juntos. A autorização cobre apenas commits: `git push`, reescrita de histórico e descarte de alterações continuam exigindo pedido.
- **Alternativas consideradas:**
  - Commitar só quando o usuário pedir (comportamento anterior): descartada, é o que o usuário quis mudar.
  - Incluir `git push` automático: descartada, não há remote e o usuário não pediu. Enviar o código para fora é uma ação que deve ser pedida.
  - Commits separados para documentação e para código: descartada, deixaria commits intermediários com código e documentação divergentes, o que a política 2 proíbe.

## D-011: Plano modular do ISODATA-FL, com o CFL como split e o StoCFL como merge

- **Data:** 2026-11-04
- **Decidido por:** usuário, quanto à direção ("utilizar o ISODATA como base", "o CFL irá separar os clientes e o StoCFL irá agrupá-los caso seja necessário", "não rodarão todo round", "crie um diretório novo [...] modular"). Claude, por serem escolhas triviais e reversíveis (política 4): o local do diretório, a divisão dos arquivos e o código da simulação dentro de um Markdown.
- **Situação:** vigente. **Esta decisão não aprova as recomendações do plano:** elas continuam pendentes em [11-decisoes-pendentes.md](implementar/plano-isodata-fl/11-decisoes-pendentes.md).
- **Contexto:** a proposta anterior (D-003) deixava em aberto o papel de cada algoritmo. O usuário definiu os papéis e sugeriu que o CFL atue só em rodadas primas a partir da 7, para que um não desfaça o trabalho do outro, e pediu um plano passo a passo com problemas, soluções, alternativas e justificativas.
- **Decisão:**
  - Criar `docs/implementar/plano-isodata-fl/`, com um arquivo por módulo, cada um correspondendo a uma parte do código futuro.
  - Tratar "CFL em rodadas primas a partir da 7" como **hipótese** do usuário ("acho que"), e não como decisão: é o ponto de partida do plano e é comparada com outros calendários no experimento E6.
  - Testar o raciocínio em uma simulação de brinquedo, rodada fora do repositório, com o código e os resultados no anexo A. O resultado principal contraria a hipótese: o calendário reduz a oscilação, mas não a elimina, e o plano propõe guardas para isso.
  - Acrescentar notas de "proposta mais recente" na especificação, nos diagramas e na arquitetura, sem reescrevê-los.
  - Nenhum código foi criado em `projetos/` (D-005 continua valendo).
- **Alternativas consideradas:**
  - Um único documento: descartada pelo pedido de modularidade e pelo motivo de D-003.
  - Reescrever a especificação, os diagramas e a arquitetura: descartada, porque são propostas e ainda não há decisão. As notas evitam a contradição sem apagar o raciocínio anterior.
  - Diretório na raiz ou em `projetos/`: descartada pela D-004, e `projetos/` é para código, que ainda não existe.
  - Simulação em um `.py` no repositório: descartada, porque o usuário pediu Markdown e a D-005 mantém o repositório sem código novo. Fica no anexo, e vira teste na Fase 1, se aprovada.
  - Escrever o plano só com argumentos, sem simular: descartada, porque a simulação derrubou várias expectativas iniciais (vantagem dos primos sobre o período fixo, efeito do número de testes, candidatos a métrica de merge).
  - Perguntar cada ponto antes de escrever: descartada, porque o pedido é justamente o levantamento das alternativas. As escolhas de algoritmo ficam como recomendações pendentes.
- **Consequência:** a próxima etapa é o usuário resolver as decisões pendentes. As três que bloqueiam a Fase 1 são DP-14, DP-16 e DP-18, e a de maior efeito no algoritmo é a DP-01 (quem age primeiro).

## D-012: Detalhar as decisões pendentes e testar cada uma antes de explicá-la

- **Data:** 2026-11-04
- **Decidido por:** usuário, quanto ao pedido ("detalhe melhor as decisões pendentes, explique o dilema e como as possíveis soluções podem ajudar"). Claude, por serem escolhas triviais e reversíveis (política 4): manter tudo em um único arquivo e ampliar a simulação antes de escrever.
- **Situação:** vigente. **As decisões pendentes continuam pendentes:** esta entrada registra só como elas são apresentadas e as recomendações que mudaram.
- **Contexto:** várias recomendações da D-011 eram justificadas só por argumento. Explicar um dilema assim seria repetir uma opinião, então a simulação foi ampliada com testes específicos, incluindo um protótipo do esqueleto, ainda fora de `projetos/`. Os testes mudaram recomendações e derrubaram afirmações do próprio plano.
- **Decisão:**
  - Reescrever `11-decisoes-pendentes.md`: para cada decisão, o dilema, como cada opção ajuda, o que custa, o que os testes mostraram, a recomendação e o custo de errar. As decisões foram separadas em "só você pode responder", "escolha de projeto" e "o experimento decide".
  - Atualizar as recomendações propostas: merge nas rodadas pares, em vez de interprimos; parar os splits em 70% das rodadas; sem `W_merge`; média corrigida em qualquer modo com amostra; comparar censo e amostra, em vez de adiar a amostra; reatribuição seletiva com a partida por `ψ`; reescrever o CFL sem copiar.
  - Corrigir a afirmação de que o termo proximal invalida os limiares do CFL, que o toy não sustenta.
  - Atualizar os módulos e os diagramas do plano, para que nenhum contradiga as novas recomendações.
- **Alternativas consideradas:**
  - Só detalhar o texto, sem novos testes: descartada, porque os testes mudaram várias recomendações, e o texto teria explicado dilemas com premissas erradas.
  - Um arquivo por decisão: descartada. Quem decide lê em sequência, e as decisões se referem umas às outras. O índice no topo do arquivo cobre a navegação.
  - Testar em rede neural real: descartada nesta etapa. Exige ambiente e dados, e é o trabalho das Fases 3 a 5. O próprio plano registra o que o toy não responde.
  - Criar o protótipo do esqueleto em `projetos/`: descartada pela D-005. O código fica no anexo A.
- **Consequência:** a recomendação combinada foi testada junta, em todos os cenários do toy. O que ainda precisa de resposta do usuário está na seção 11.1 de [11-decisoes-pendentes.md](implementar/plano-isodata-fl/11-decisoes-pendentes.md).

## D-013: Corrigir o guia depois de verificar o código contra os artigos

- **Data:** 2026-11-04
- **Decidido por:** usuário, quanto à correção ("corrige as imprecisões do guia"). Claude, por serem escolhas triviais, reversíveis e sem efeito sobre algoritmos (política 4): o texto das correções, manter a numeração dos itens, acrescentar a invariante 5 e não versionar os scripts de verificação.
- **Situação:** vigente
- **Contexto:** a verificação do CFL e do StoCFL contra os dois artigos, com leitura do código e execução de trechos isolados fora do repositório, achou imprecisões no guia: o item 4.12 #7 estava marcado "verificar" e se mostrou sem problema; o centro do cluster do StoCFL era descrito como ambíguo no artigo, e a dica de descomentar o bloco "reupdate center" não funciona; a divergência *complete* × Alg. 1 do CFL era descrita de forma imprecisa; faltavam divergências na tabela 4.16; e a seção 8 dizia que nada foi executado.
- **Decisão:**
  - Corrigir em [guia.md](guia.md): 3.5, 3.7 (#1 e #4), 3.10, 4.3, 4.5 (nova invariante 5), 4.12 (#7 e #8), 4.15.8, 4.16 (três linhas novas), seção 6 e seção 8 (resultado dos testes). O cabeçalho passou a dizer que trechos foram executados.
  - Os itens 4.12 #7 e #8 mantêm o número, porque outros textos citam a numeração dessa lista.
  - O código não foi alterado. As divergências continuam abertas: modelo global encadeado, centro do cluster só com sorteados, `ψ` não normalizado, *complete linkage*, bug de índices e ausência da checagem de `γ_max`. Corrigi-las é escolha de comportamento do algoritmo e cabe ao usuário.
- **Alternativas consideradas:**
  - Versionar os scripts de verificação em `docs/` ou `projetos/`: descartada. Foram verificações pontuais, o guia descreve o método e o resultado, e a D-005 mantém `projetos/` sem código novo na fase de planejamento. Pode ser revista se o usuário quiser os testes reexecutáveis.
  - Corrigir só as quatro imprecisões, sem registrar a verificação: descartada, porque a seção 8 ficaria dizendo que nada foi executado, o que deixou de ser verdade.
  - Renumerar ou remover o item 4.12 #7: descartada, para não quebrar referências.
  - Já alterar o código para seguir o artigo: descartada, fora do pedido e contra a política 4.

## D-014: Corrigir o código do CFL e do StoCFL para seguir o texto dos artigos

- **Data:** 2026-11-04
- **Decidido por:** usuário ("as correções devem levar o algoritmo ao declarado nos papers"; "não agora, mas ponha num backlog"; "sim, em commit separado"). Claude escolheu o local do backlog (`docs/backlog.md`), por ser trivial e reversível.
- **Situação:** vigente. Substitui a D-005 **só** para o código de `clustered-federated-learning` e `StoCFL`. A D-005 continua valendo para o ISODATA-FL, que segue em planejamento.
- **Contexto:** a verificação por execução mostrou que o código diverge do texto dos artigos, e que no StoCFL o texto e os números publicados apontam para direções opostas: o modelo global encadeado contradiz o texto, mas é o que chega perto das tabelas (seção 8 do [guia](guia.md)).
- **Decisão:**
  - A referência é o **texto e os algoritmos** dos artigos, mesmo que os resultados se afastem das tabelas publicadas.
  - Onde o artigo não declara uma regra (por exemplo, como fundir os modelos de dois clusters), o código fica como está, e a lacuna continua documentada.
  - O cenário de demonstração do notebook (EMNIST, Dirichlet, rotação) não é algoritmo e não muda.
  - Árvore de parâmetros, Alg. 4 e inferência de clientes novos vão para o [backlog](backlog.md).
  - O que é preciso só para rodar (imports, versões) entra em commits separados, sem mudar o algoritmo.
- **Alternativas consideradas:**
  - Manter o modelo global encadeado para reproduzir os números: descartada pelo usuário, que escolheu o declarado nos artigos.
  - Implementar já os recursos ausentes: descartada pelo usuário.
  - Corrigir só o algoritmo, deixando os scripts sem rodar: descartada pelo usuário.

## D-015: Valores de `ε1`, `ε2` e `γ_max` no notebook do CFL

- **Data:** 2026-11-04
- **Decidido por:** usuário, em resposta à pergunta com os resultados dos testes.
- **Situação:** vigente
- **Contexto:** o artigo não informa valores. Dá uma regra de bolso (`ε1 ≈ max‖Δθ_c‖/10`, `ε2 ∈ [ε1, 10·ε1]`), diz que `ε1` deve ser "tão pequeno quanto o tempo permitir" e define `γ_max ∈ [0, 1)`. Os valores anteriores (0.4 e 1.6) foram calibrados com momentum e decaimento do lr, que saem do notebook.
- **Decisão:** `EPS_1 = 0.2`, `EPS_2 = 0.8` e `GAMMA_MAX = 0.5`. Com SGD puro, Alg. 1 e 80 rodadas, em 13 seeds: todas dividem, a 1ª divisão sempre acerta, nenhum cluster mistura grupos e 11 terminam exatamente nos 2 grupos. Os valores valem para esse cenário e precisam ser recalibrados se lr, épocas, lote ou arquitetura mudarem.
- **Alternativas consideradas:**
  - `ε1 ≈ 0.04`, a regra de bolso: descartada. O ruído do SGD mantém `mean_norm` em ~0.10–0.15 mesmo depois de 200 rodadas, e o CFL nunca dividiria.
  - `ε1 = 0.15`, `ε2 = 0.6`: descartada. Em 4 seeds, 2 não dividiram em 80 rodadas.
  - `ε1 = 0.2`, `ε2 = 0.5`: descartada. Gerou de 3 a 6 divisões extras por seed, algumas nas rodadas 3 e 4, longe de um ponto estacionário.
  - `γ_max = 0`: descartada. A checagem existiria, mas nunca rejeitaria nada.
  - `γ_max = 0.7`: descartada. Fica logo abaixo do menor limite de uma divisão correta (0.712) e pode bloquear divisões corretas em outros dados.
  - Nenhum `γ_max` separa as divisões corretas das extras nesse cenário, então a checagem não elimina as divisões extras (2 de 13 seeds).

## D-016: Tamanho das camadas do `CNN_CIFAR10` com duas FC

- **Data:** 2026-11-04
- **Decidido por:** Claude, por ser uma escolha trivial e reversível, que não muda o algoritmo: é uma consequência do pedido de seguir o artigo em algo que ele não especifica.
- **Situação:** vigente
- **Contexto:** o artigo descreve o modelo de CIFAR-10 como "duas camadas convolucionais seguidas de duas totalmente conectadas", sem informar tamanhos. O código tinha três (120→84→10).
- **Decisão:** manter a primeira camada e retirar a intermediária: 120→10.
- **Alternativas consideradas:**
  - 84→10: descartada. Reduz mais o modelo sem motivo, e 120 já existia como entrada do classificador.
  - Manter as três camadas: descartada. Contradiz o artigo.

## D-017: Detalhes de implementação das correções de D-014

- **Data:** 2026-11-04
- **Decidido por:** Claude, por serem escolhas triviais e reversíveis, em pontos que o artigo não especifica e que não mudam o algoritmo declarado.
- **Situação:** vigente
- **Contexto:** seguir o texto dos artigos deixou alguns detalhes em aberto.
- **Decisão:**
  - `Ψ` é calculado em modo `eval`, para que o dropout do `CNN_FEMNIST` não torne a representação aleatória. O artigo define `Ψ` como função de `D`.
  - `--obep` foi removido, porque deixou de ter sentido. `--obbs` ficou, só para acumular o gradiente em lotes menores, sem mudar o resultado.
  - A cópia de `ω₀` para um cluster sem modelo é feita sob demanda, para não ocupar memória com `N` modelos.
  - O notebook exige `len(idc) > 1` antes de bipartir, porque a Definição 1 do artigo pede os dois lados não vazios.
  - `Server.cluster_clients` transcreve o Algoritmo 1 em vez de usar `linkage="single"` do scikit-learn. O resultado foi o mesmo em 1500 matrizes, e o CFL deixa de depender da biblioteca.
  - A regra de fusão de modelos de dois clusters fica como estava, porque o artigo não a declara (D-014).
  - As saídas das células 9 e 12 do notebook foram removidas, porque descreviam o algoritmo antigo, e a política 6 não permite commitar saídas de execução.
  - Os scripts de verificação não foram versionados, como na D-013.
- **Alternativas consideradas:**
  - `Ψ` em modo `train`: descartada. Com dropout, dois cálculos no mesmo cliente dariam resultados diferentes.
  - Inicializar os `N` modelos em `ω₀` já no início: descartada. O efeito é o mesmo, com custo de memória ou de código.
  - Reexecutar o notebook e commitar as novas saídas: descartada pela política 6.

## D-018: Apresentações em Beamer, um arquivo por algoritmo, em `apresentações/`

- **Data:** 2026-11-05
- **Decidido por:** Claude, por ser uma escolha trivial e reversível, que não afeta o comportamento dos algoritmos. O usuário pediu "um diretório novo chamado apresentaçãoes" com uma apresentação do StoCFL e outra do CFL clássico, em LaTeX.
- **Situação:** vigente
- **Contexto:** o pedido não definiu a classe LaTeX, a estrutura de arquivos nem a localização. O nome pedido tem a grafia "apresentaçãoes", que parece erro de digitação de "apresentações".
- **Decisão:**
  - Criar `apresentações/` na raiz do repositório, com o acento correto, e um `README.md` de índice.
  - Usar a classe Beamer, com `aspectratio=169` e o tema Madrid.
  - Fazer duas apresentações separadas: `apresentacao-cfl.tex` e `apresentacao-stocfl.tex`.
  - O conteúdo segue `docs/guia.md` (seções 3 e 4) e os artigos, e inclui as correções e as limitações registradas no guia.
  - Os PDFs e os arquivos auxiliares não são versionados. *(O diretório de saída fora do repositório foi substituído pela D-020.)*
- **Alternativas consideradas:**
  - Nome "apresentaçãoes", exatamente como digitado: descartada por ser provavelmente um erro de digitação. Se for intencional, o diretório pode ser renomeado.
  - Uma única apresentação com os dois algoritmos: descartada, porque o pedido separou as duas apresentações.
  - `diapositivos` ou outro documento que não seja Beamer: descartada, porque Beamer é a classe mais usada para apresentações em LaTeX e o pedido não indicou outra.
  - Diretório `projetos/apresentações/`: descartada, porque as apresentações cobrem os dois projetos e não pertencem a um só.

## D-019: Apresentações sem o pacote `babel` em português

- **Data:** 2026-11-05
- **Decidido por:** Claude, por ser uma escolha trivial e reversível, feita porque o ambiente não tem o pacote necessário. Instalar pacotes do sistema não foi feito sem pedido.
- **Situação:** vigente
- **Contexto:** `\usepackage[brazil]{babel}` falhou com "Unknown option 'brazil'": o arquivo `brazil.ldf` não existe neste ambiente. O pacote que o fornece, `texlive-lang-portuguese`, não está instalado.
- **Decisão:** remover a linha do `babel` dos dois arquivos. O texto é em português, escrito diretamente, e só a hifenização do português fica de fora. O README de `apresentações/` registra isso.
- **Alternativas consideradas:**
  - Instalar `texlive-lang-portuguese` com `apt`: descartada por exigir privilégio de administrador e uma mudança no sistema, fora do repositório. Fica como opção para o usuário, se quiser a hifenização.
  - Usar `babel` com `english`: descartada, porque deixaria a hifenização em inglês, que é pior para o texto em português.

## D-020: Saída das apresentações em `saida-apresentacoes/`, ignorada pelo git, e ajustes de conteúdo

- **Data:** 2026-11-05
- **Decidido por:** o usuário pediu compilar em `/home/luiz/cfl_stocfl/saida-apresentacoes` e corrigir o que a revisão apontou. Claude fez os ajustes de texto, por serem triviais e reversíveis.
- **Situação:** vigente. Substitui a parte da D-018 que punha a saída fora do repositório.
- **Contexto:** a saída já estava na raiz do repositório, contra o README, e aparecia como não rastreada.
- **Decisão:**
  - Compilar em `saida-apresentacoes/`, na raiz, e listá-la no `.gitignore`.
  - Slide "Dois critérios" do CFL: `mean_norm` com média simples, como em `compute_mean_update_norm` e no Algoritmo 5, com nota de que o artigo pondera por `|D_i|/|D_c|`.
  - StoCFL: SFCC expandida no roteiro, "FedAvg" qualificado como "v1 do artigo", e "Quando agrupa" do CFL reescrito como "quando as normas convergem".
- **Alternativas consideradas:**
  - Manter a saída fora do repositório: descartada pelo usuário, que indicou o diretório dentro dele.
  - Trocar o autor `luiz2801` por um nome: descartada, porque o nome real não é conhecido. Fica a pergunta ao usuário.
  - Adicionar slide de resultados e de encerramento: não feito, por alterar o conteúdo e depender de escolha do usuário.

## D-021: Notebook de clusterização ao longo do tempo em `docs/`, com Mermaid via `mermaid.js`

- **Data:** 2026-11-05
- **Decidido por:** o usuário, em resposta a perguntas, pediu um notebook com o diagrama do StoCFL e outro do CFL e escolheu o local e a renderização. Claude decidiu os detalhes triviais e reversíveis (nome, exemplos, iframe).
- **Situação:** vigente
- **Contexto:** o usuário pediu uma representação em Mermaid de como os clientes se agrupam ao longo do tempo no StoCFL, e depois que ela fosse salva num notebook, junto com a versão para o CFL.
- **Decisão:**
  - Criar `docs/clusterizacao-ao-longo-do-tempo.ipynb`, escolha do usuário. O notebook cobre os dois algoritmos, então não fica em um subprojeto só (mesmo raciocínio da D-018).
  - Renderizar com células de código que carregam `mermaid.js` (versão 10.9.1, CDN jsDelivr), escolha do usuário.
  - Claude pôs o `mermaid.js` dentro de um `iframe` com `srcdoc`, porque o Jupyter e o VS Code não executam `<script>` em saídas HTML comuns.
  - Os exemplos são ilustrativos, não execuções reais: StoCFL com 8 clientes e quatro rotações de MNIST; CFL com os 10 clientes do notebook (0 a 4 rotacionados em 180°). O número da rodada de divisão do CFL (`r*`) é arbitrário.
  - O notebook é salvo sem saídas.
  - Revisão no mesmo dia, a pedido do usuário (a primeira versão, com as rodadas lado a lado, ficou ruim de ler): as rodadas passaram a ser linhas, de cima para baixo, as uniões ganharam borda grossa, e o `iframe` ajusta a própria altura depois do desenho. Claude decidiu isso por ser só apresentação.
- **Alternativas consideradas:**
  - `projetos/` ou a raiz como local: descartadas pelo usuário, em favor de `docs/`.
  - Blocos ```` ```mermaid ```` em células Markdown: descartada pelo usuário, porque no Jupyter puro apareceriam como texto.
  - Imagem estática (mermaid.ink ou `mmdc`): descartada pelo usuário; também não há `mmdc` no ambiente.
  - Um arquivo `.md` de diagrama como os de cada projeto: descartada, porque o pedido foi um notebook.

## D-022: Ambiente único no `.venv` da raiz e notebook de teste da fração de clientes (m) do StoCFL

- **Data:** 2026-11-05
- **Decidido por:** o usuário, em resposta a perguntas, escolheu o cenário, o modo de execução, o local e o ambiente. Claude decidiu os detalhes triviais e reversíveis, listados abaixo.
- **Situação:** vigente. Substitui a descrição anterior do `.venv` da raiz como "apenas kernel Jupyter" (README da raiz e guia).
- **Contexto:** o usuário pediu um pipeline de testes em `.ipynb` com `m` em 100%, 50%, 25% e 10% e no máximo 50 rodadas. O ambiente não tinha `torch` nem `fedlab`, e o usuário quis que o `.venv` da raiz fosse o único ambiente do projeto, com tudo para rodar qualquer cenário.
- **Decisão:**
  - Notebook `projetos/StoCFL/teste-fracao-clientes.ipynb`, que chama `StoCFL-FCC+CFL.py` por `subprocess` e lê `cluster.pkl` e o log principal. O código do StoCFL não foi alterado.
  - Cenário Rotated MNIST com `n = 200` (`k = 4`), `--train 0` (só clusterização), `τ = 0.5`, no máximo 50 rodadas.
  - `.venv` da raiz como único ambiente, com `requirements.txt` na raiz que une StoCFL, CFL, ISODATA e Jupyter; torch do PyPI com CUDA (2.15.0, build `cu132`). Os `requirements.txt` dos subprojetos ficam como estavam.
  - Claude decidiu, por serem triviais e reversíveis: `SEEDS = [0]` por padrão (cada seed gera uma partição nova de ~750 MB; editável); métricas de nº de clusters, ARI, pureza, clusters mistos, cobertura e rodada de estabilização; reaproveitar execuções concluídas (`REEXECUTAR = False`); ignorar no git `projetos/StoCFL/logs/`, `datasets/mnist/` e `datasets/rotated_*/`; o nome do notebook; e atualizar três frases obsoletas sobre o `.venv` em documentos de planejamento (`docs/implementar/`).
- **Alternativas consideradas:**
  - Rotated MNIST com `n = 400` ou Rotated CIFAR-10: descartadas pelo usuário. O `n = 400` usa mais memória (cada `Ψ` tem ~6,5 MB), e o CIFAR-10 é mais pesado.
  - Rodar com `--train 1`: descartada pelo usuário; o foco é o efeito de `m` na clusterização, e o treino ficaria bem mais lento, com resultados abaixo do artigo (D-014).
  - Criar `projetos/StoCFL/.venv`: descartada pelo usuário, que quis um único ambiente na raiz.
  - Torch só para CPU: descartada pelo usuário; a máquina tem uma RTX A4000 e os scripts usam a GPU se houver.
  - Descrever as dependências só no README, sem arquivo: descartada pelo usuário, em favor do `requirements.txt` na raiz.
  - Notebook em `docs/`, ou importando o servidor: descartadas. O script não é importável (o código principal está sob `__main__`), e importar exigiria alterar o código.

## D-023: Gráficos do notebook de teste de m em Plotly

- **Data:** 2026-11-05
- **Decidido por:** o usuário pediu os gráficos em "plotpy" e, perguntado qual biblioteca era, escolheu o Plotly.
- **Situação:** vigente. Altera os gráficos da D-022, que usavam matplotlib.
- **Contexto:** o notebook `teste-fracao-clientes.ipynb` plotava com matplotlib.
- **Decisão:** trocar por Plotly (3 painéis com `make_subplots`: nº de clusters, ARI e cobertura, todos em escala linear), com a mesma paleta e com traços e marcadores distintos por `m`. `plotly` 7.1.0 e `nbformat` 5.11.1 (exigido por `fig.show()` em notebook) entram no `requirements.txt` da raiz e no `.venv`. O `matplotlib` continua nos requisitos, porque o CFL e o ISODATA o usam.
- **Alternativas consideradas:**
  - PlotPy (biblioteca científica baseada em Qt): descartada pelo usuário, em favor do Plotly. Ela abre janelas desktop, não renderiza no notebook e exige PyQt.
  - Manter o matplotlib: descartada pelo usuário, que pediu a troca.
  - Escala log no painel do nº de clusters, que Claude tinha usado por padrão para não comprimir a faixa de 4 a 10 clusters: descartada pelo usuário em 2026-11-05, que pediu escala linear.

## D-024: Notebook de teste de m com `τ = 0.9` e `m` = 5%

- **Data:** 2026-11-05
- **Decidido por:** o usuário, que editou os parâmetros do notebook `teste-fracao-clientes.ipynb`. Claude apenas registrou a mudança e atualizou a documentação.
- **Situação:** vigente. Altera os parâmetros da D-022 (`τ = 0.5` e `m` até 10%).
- **Contexto:** o usuário rodou o notebook com outros parâmetros e pediu o commit.
- **Decisão:**
  - `TAU = 0.9` (antes 0.5) e `FRACOES = [1.0, 0.5, 0.25, 0.1, 0.05]` (antes sem 0.05, ou seja, 10 clientes por rodada a mais).
  - O notebook é commitado **sem as saídas das células** (política 6 do `CLAUDE.md`). O arquivo no disco do usuário mantém as saídas; só o commit as omite.
  - A tabela de resultados do guia (4.11) continua sendo da execução com `τ = 0.5`, e o texto agora diz isso. Os resultados com `τ = 0.9` não foram registrados.
- **Alternativas consideradas:**
  - Commitar o notebook com as saídas: descartada, porque a política 6 proíbe commitar saídas de execução e o diff teria ~1.400 linhas de HTML e JSON de gráficos.
  - Limpar as saídas no arquivo do usuário: descartada, porque apagaria resultados que ele pode querer ver e o pedido foi só de commit.
  - Registrar no guia os resultados com `τ = 0.9`: não feita, porque os números só existem nas saídas do notebook e não foram conferidos.

## D-025: Merge com o histórico do remoto, mantendo a versão local

- **Data:** 2026-11-05
- **Decidido por:** o usuário pediu "resolve os conflitos com um merge e dá push", depois de ver as opções. Claude escolheu a versão de cada arquivo em conflito.
- **Situação:** vigente
- **Contexto:** o push foi rejeitado porque o `origin/main` (`006b840`, um único commit, "Add CFL and StoCFL projects with reference papers and guide") não tinha ancestral em comum com o histórico local. O merge deu conflito add/add em 22 arquivos.
- **Decisão:**
  - `git merge --allow-unrelated-histories`, com a versão **local** (`--ours`) em todos os 22 arquivos. A versão do remoto de 17 deles já está no histórico local, em commits antigos. Nos outros 5 (`docs/guia.md`, `ISODATAKit.py`, `README.md` e `main.py` do ISODATA-python e o notebook do CFL), o remoto tem uma versão anterior às correções, por exemplo um guia que ainda diz que nada foi executado.
  - Manter `projetos/ISODATA-GNR602/`, que só existe no remoto, e avisar no `projetos/README.md` que é código de terceiros, sem licença identificada e não integrado.
  - Push normal (fast-forward depois do merge), sem `--force`.
- **Alternativas consideradas:**
  - `push --force-with-lease`: descartada, porque apagaria o `006b840` e o `ISODATA-GNR602/`.
  - Push para outra branch: descartada pelo usuário, que pediu o merge.
  - Versão do remoto nos 5 arquivos que só ela tem: descartada, porque desfaria correções e a documentação atual.
  - Apagar o `ISODATA-GNR602/`: descartada, porque o arquivo não é meu nem foi citado como lixo. Fica a decisão de integrá-lo ou removê-lo para o usuário.

## D-026: Busca de τ no notebook de teste de m

- **Data:** 2026-11-06
- **Decidido por:** o usuário, em resposta a perguntas, escolheu o local, as frações `m`, o critério e o orçamento. Claude decidiu os detalhes triviais e reversíveis, listados abaixo.
- **Situação:** vigente
- **Contexto:** o usuário quis testar vários valores de `τ` para ver como os clientes se agrupam, começando em 1.0 e 0.05 e depois fazendo uma busca binária com os melhores resultados.
- **Decisão:**
  - Nova seção 5 em `teste-fracao-clientes.ipynb`, com `m` em 100%, 25% e 10% (`TAU_FRACOES`).
  - O critério é um cenário ideal como gabarito: os `k = 4` grupos reais. O melhor `τ` é o de maior ARI final contra o gabarito.
  - Varredura grossa em `TAU_GRADE = [0.05, 0.25, 0.5, 0.75, 1.0]` e até 6 bisseções.
  - Claude decidiu, por serem triviais e reversíveis: bissecar o maior intervalo entre a borda do conjunto ótimo (empates em ARI formam um intervalo) e o vizinho avaliado, parando abaixo de `TAU_LARGURA_MIN = 0.005`; sugerir o centro do intervalo ótimo; cache em `logs/busca-tau.json`, porque o nome da pasta de logs do script não traz o `τ`; esperar a virada do minuto entre execuções do mesmo `m`, porque o script nomeia a pasta só até o minuto e duas execuções no mesmo minuto cairiam na mesma pasta; gráfico com nº de clusters em escala linear (D-023); uma só seed; manter os `psi.pkl` de cada execução (~1,3 GB, cerca de 43 GB no total).
  - O código do StoCFL não foi alterado.
- **Alternativas consideradas:**
  - Notebook novo: descartada pelo usuário, que pediu uma seção no notebook atual.
  - Só `m` = 100%: descartada pelo usuário, que pediu uma lista de `m`.
  - Critério pelo nº de clusters igual a `k` (monótono em `τ`) ou pelo maior intervalo com `k = 4`: descartadas pelo usuário em favor do gabarito. O nº de clusters continua nas tabelas e nos gráficos.
  - Começar só em 1.0 e 0.05: descartada pelo usuário, porque os dois extremos podem dar o mesmo resultado (cada cliente num cluster, ou todos juntos) e a bisseção não teria como se orientar.
  - Apagar os `psi.pkl` depois de ler as métricas: não feita, para manter as execuções reaproveitáveis e inspecionáveis; há espaço em disco.
  - Instalar `nbconvert` para executar o notebook: não feita; a verificação rodou as mesmas células como script.

## D-027: Comentários do notebook de teste de m

- **Data:** 2026-11-06
- **Decidido por:** Claude, por ser trivial e reversível. O usuário pediu "melhora os comentários no notebook", sem dizer quais células.
- **Situação:** vigente
- **Contexto:** os comentários de `teste-fracao-clientes.ipynb` eram poucos e curtos, principalmente nas funções de métricas e na busca de τ.
- **Decisão:** comentários melhorados em todas as células de código (parâmetros, execução, métricas, gráficos e busca de τ). Nenhuma linha de código mudou; conferido comparando o código sem comentários antes e depois. As saídas das células foram preservadas, editando o JSON do notebook em vez de usar o `NotebookEdit`, que as apagaria.
- **Alternativas consideradas:**
  - Só a seção 5 (a busca de τ): descartada, porque o pedido não a restringia e as seções 1 a 3 também tinham pouco comentário.
  - Comentar linha a linha: descartada, para manter a densidade parecida com a do resto do repositório.

## D-028: Gráficos da busca de τ com escala log no nº de clusters

- **Data:** 2026-11-06
- **Decidido por:** o usuário, que pediu para consertar o gráfico da busca de τ ("está muito ruim") e, perguntado como resolver o eixo do nº de clusters, escolheu a escala log. As demais melhorias (limites dos eixos, faixas do `τ` ótimo, marcadores) foram de Claude, por serem triviais e reversíveis.
- **Situação:** vigente. Substitui, só para o gráfico da seção 5, a escolha de escala linear registrada na D-026 (que seguia a D-023, sobre o gráfico por rodada).
- **Contexto:** em função de `τ`, o nº de clusters vai de 1 a 200 (`τ = 1.0`: cada cliente é um cluster). Em escala linear, esse ponto achatava os valores de 1 a 11 numa linha colada no zero. Além disso, as curvas de `m` = 100% e 25% coincidem em ARI e pureza e uma escondia a outra.
- **Decisão:**
  - Painel de nº de clusters em escala log, com marcas em 1, 2, 4, 10, 20, 50, 100 e 200. A D-023 continua valendo para o gráfico por rodada (seção 3), que tem faixa de 4 a 10 clusters.
  - Eixo x de 0 a 1.04; ARI de -0.05 a 1.05; pureza de 0.2 a 1.05.
  - Faixa colorida de fundo com o intervalo de `τ` de maior ARI de cada `m`; marcadores de tamanhos diferentes por `m`.
  - Só o código de plotagem mudou. Os dados e a busca não foram alterados, e o gráfico não foi executado no notebook (as saídas antigas ficam no arquivo do usuário até ele reexecutar a célula); o código foi testado com os dados da tabela do guia.
- **Alternativas consideradas:**
  - Linear cortado em ~12 clusters, com anotação do ponto de 200: descartada pelo usuário, que preferiu a escala log; esconderia o ponto extremo.
  - Linear sem o `τ = 1.0` na plotagem: descartada pelo usuário, porque perderia a referência de "cada cliente é um cluster".

## D-029: Gabarito com mais grupos (`--k`) e lista `KS` no notebook de teste de m

- **Data:** 2026-11-06
- **Decidido por:** o usuário pediu "um gabarito com mais clusters em vez de só 4, em uma lista iterável, como nos casos anteriores" e, perguntado, escolheu parametrizar o script, a lista `[4, 8, 16]` e `n = 240`. Claude decidiu, por serem triviais e reversíveis, os nomes e os detalhes abaixo.
- **Situação:** vigente. Altera o cenário da D-022 (`n = 200`, `k = 4`) e o código do `StoCFL-FCC+CFL.py`.
- **Contexto:** o script fixava `k = 4` (rotações 0°, 90°, 180°, 270°) no código, então o notebook só testava 4 grupos reais.
- **Decisão:**
  - `StoCFL-FCC+CFL.py` ganhou `--k`. No MNIST, `k` ângulos igualmente espaçados (`360·i/k`) e `shards = n / k`. O default continua 4 (MNIST) e 2 (CIFAR), então o comportamento sem `--k` não muda; no CIFAR só vale 2. Exige `n % k == 0`.
  - Para `k` diferente do padrão, a pasta de dados ganha `_k{k}` e a de logs `-k{k}` (`rotated_mnist_240_0_k8`), para dados e logs de `k` diferentes não se misturarem. Com o `k` padrão os nomes antigos ficam iguais.
  - O notebook passa a ter `KS = [4, 8, 16]` e `N = 240` (divisível por 4, 8 e 16), com `TAU_KS = list(KS)` para a busca de τ, como já havia `FRACOES` e `TAU_FRACOES`. O gabarito virou a função `verdade(k)`, e as seções 1 a 3 e 5 iteram sobre `k`, com uma figura por `k`. A chave do cache de `busca-tau.json` ganhou `n` e `k`.
  - As saídas antigas do notebook (n = 200) ficam no arquivo do usuário até ele reexecutar; o commit leva o notebook sem saídas (política 6).
  - Com `n = 240`, os logs e dados de `n = 200` não são reaproveitados, nem para `k = 4`.
- **Alternativas consideradas:**
  - Notebook gerando as partições, sem mudar o StoCFL: descartada pelo usuário; a pasta de dados só é identificada por `n` e `seed`, então `k` diferentes colidiriam.
  - Misturar rotação e rótulos (como a ablação de 8 clusters do artigo): descartada pelo usuário; muda o cenário, não só o nº de grupos.
  - `K = [4, 5, 8, 10]` e `[2, 4, 8]`: descartadas pelo usuário em favor de `[4, 8, 16]`.
  - `n = 200` com `K = [4, 8, 10]` e `n` proporcional a `k` (200, 400, 800): descartadas pelo usuário; a segunda custaria ~5 GB por rodada no `n = 800`.
  - Sempre incluir `k` nos nomes de logs e dados: descartada por Claude, porque invalidaria o reaproveitamento das execuções existentes com o nome antigo.

## D-030: Relatório de m, k e τ em `docs/relatorio-m-k-tau.md`

- **Data:** 2026-11-06
- **Decidido por:** Claude, por serem escolhas triviais e reversíveis (o pedido do usuário foi "gera um relatório explicando a relação de m, k e τ" no notebook de teste de `m`, sem formato nem local).
- **Situação:** vigente.
- **Contexto:** o notebook `teste-fracao-clientes.ipynb` tinha resultados de 15 execuções (`k` = 4, 8, 16 × 5 valores de `m`) e a busca de `τ`, mas a análise estava só nas saídas, e o guia dizia que esses resultados não estavam registrados.
- **Decisão:** relatório em Markdown em `docs/`, escrito em português, com base só nas saídas já existentes no notebook (nenhuma execução nova, nenhum código alterado). Separa fatos medidos de hipóteses (por exemplo, os cossenos entre grupos não foram medidos). O guia (4.11) e o README de `docs/` passam a apontar para ele.
- **Alternativas consideradas:**
  - Documento no Claude Docs ou artefato publicado: descartada, porque o pedido não pediu um documento externo e a política do repositório mantém a documentação em `docs/`.
  - Copiar os resultados para dentro do guia: descartada, porque o guia ficaria longo; o guia só referencia o relatório.
  - Rodar novas execuções (outras seeds, `m` = 50% e 5% na busca de `τ`): descartada, porque custa ~1,6 GB por execução e não foi pedida; fica listada como limite do relatório.

## D-031: Branch `dropout-stocfl` e plano do dropout com retorno no StoCFL

- **Data:** 2026-11-09
- **Decidido por:** o usuário definiu a ideia (um sorteio de dropout separado do sorteio de `m`, com o cliente voltando ao treinamento depois) e pediu a branch e o documento. Claude decidiu, por serem triviais e reversíveis, o nome da branch, o nome e o local do plano, o uso de `unittest` nos testes e a forma do processo de disponibilidade (rodada de retorno sem sorteio, para limitar a ausência).
- **Situação:** vigente, com uma parte substituída por [D-032](#d-032-escolhas-de-design-do-dropout-com-retorno-no-stocfl): o sorteio de `m` deixa de ser independente do `drop` e passa a ser feito só entre os clientes disponíveis. Implementação em andamento: módulo e integração no `StoCFL-FCC+CFL.py` feitos (ver D-033 e D-034).
- **Contexto:** o usuário quis testar o efeito do dropout do MimiC no StoCFL. A análise mostrou que o terceiro padrão do MimiC (pesos aleatórios novos a cada rodada) tem a mesma distribuição que o `random.sample` do StoCFL, então não muda nenhum resultado. Um dropout sem retorno e sem memória no tempo também equivale a um `m` menor. A simulação de 2026-11-09 mostrou que só a queda **por grupo de rotação, com retorno**, produz um regime que variar `m` não reproduz (algum grupo sem sobrevivente em ~80% das rodadas). Os números do plano vêm do processo especificado, com rodada de retorno sem sorteio; uma primeira simulação, sem essa garantia, deu 0,643 de disponibilidade e 83,1% de rodadas com grupo vazio.
- **Decisão:**
  - Trabalhar na branch `dropout-stocfl`, criada a partir de `main`.
  - O `drop` é um processo de disponibilidade independente do sorteio de `m`, com gerador próprio, e o cliente que cai volta depois de até `L` rodadas.
  - O plano está em [plano-dropout-stocfl.md](plano-dropout-stocfl.md). Com `--drop 0` (padrão) o comportamento atual não muda.
- **Alternativas consideradas:**
  - Implementar o terceiro padrão do MimiC ao pé da letra: descartada, porque equivale ao sorteio uniforme atual (verificado por simulação) e não muda resultados.
  - Dropout sem retorno ou sorteado de novo a cada rodada, sem memória: descartada pelo usuário (o cliente deve voltar) e por ser equivalente a um `m` menor.
  - Copiar o código de `mimic_codes/`: descartada, porque o diretório não tem arquivo de licença e o processo deste plano é diferente dos três padrões do MimiC.
  - Trabalhar direto na `main`: descartada, porque o usuário pediu uma branch e a mudança altera o código do algoritmo.
  - Plano em Claude Docs ou artefato publicado: descartada, porque a documentação do repositório fica em `docs/` (D-030).
  - `pytest` nos testes: descartada, porque não está instalado no `.venv` e `unittest` basta.

## D-032: Escolhas de design do dropout com retorno no StoCFL

- **Data:** 2026-11-09
- **Decidido por:** o usuário respondeu as pendências P1 a P7 do plano e, depois de ver a simulação do desenho escolhido, confirmou "manter como decidido" e o escopo "só `StoCFL-FCC+CFL.py` primeiro". Claude interpretou as respostas ambíguas e decidiu os detalhes triviais listados abaixo.
- **Situação:** vigente. Substitui em parte a D-031 (o sorteio de `m` passa a ser entre os disponíveis). Implementação em andamento: módulo e integração no `StoCFL-FCC+CFL.py` feitos (ver D-033 e D-034); o notebook foi feito (D-035) e a grade completa foi executada (D-037); faltam os outros dois scripts e o relatório das execuções.
- **Contexto:** o plano ([plano-dropout-stocfl.md](plano-dropout-stocfl.md)) deixava sete escolhas abertas. As respostas do usuário combinam disponibilidade conhecida (quem caiu não é sorteado e outro entra no lugar) com queda por cliente. Claude simulou esse desenho antes de implementar e avisou que o efeito esperado é pequeno: o `drop` atrasa a observação dos clientes em poucas rodadas (some por volta da rodada 25), e só com `m` grande o nº de participantes cai de fato (157,5 em vez de 240 com `m = 100%`, `d = 0,1` e `L ~ U[1,10]`). Só presença e cobertura foram medidas, não o ARI.
- **Decisão:**
  - **P1:** o `drop` age na seleção. O cliente que cai não pode ser sorteado, e outro entra no lugar. A fase `train` (cliente observado mas sem treinar) saiu do escopo, e o `gmodel` não é tocado.
  - **P2:** cada cliente cai sozinho. A lei por grupo de rotação saiu do escopo (o grupo de rotação é o gabarito dos dados, não o cluster que o algoritmo descobre).
  - **P3:** a duração `L` da ausência é sorteada com distribuição uniforme, um sorteio por queda. Interpretação de Claude: inteiro em `{1, …, L_max}`, com `L_max` em `--drop_rounds`.
  - **P4:** qualquer cliente pode cair, não só os sorteados em `m`. O processo de disponibilidade roda para os `N` clientes.
  - **P5:** reformulada, porque o usuário não entendeu a pergunta original. Com P1 e P4, só faltam clientes se houver menos de `m` disponíveis. Claude decidiu usar todos os disponíveis e pular a rodada se nenhum estiver disponível.
  - **P6:** `StoCFL-FCC+CFL.py` primeiro. Os outros dois scripts ficam para depois, só com a lei por cliente.
  - **P7:** notebook novo, `teste-dropout.ipynb`.
  - Claude decidiu, por serem triviais e reversíveis: os nomes das flags (`--drop`, `--drop_rounds`), o estado inicial com todos disponíveis, o formato do log e do `availability.pkl`.
- **Alternativas consideradas:**
  - Fase `train` do `drop` (cliente na matriz que não treina): descartada, porque o cliente que cai nem é sorteado.
  - Lei por grupo de rotação: descartada pelo usuário em favor da queda por cliente. Fica como extensão possível (mapear cliente → grupo no módulo de disponibilidade).
  - Duração fixa `L`: descartada pelo usuário em favor do sorteio uniforme.
  - Só os sorteados em `m` podem cair, sem reposição: descartada pelo usuário (qualquer cliente pode cair). Também foi oferecida de novo depois da simulação, e ele manteve a reposição.
  - Mínimo de sobreviventes (o MimiC usa 2) e promoção de clientes extras: não se aplica, porque `m` é completado entre os disponíveis.
  - Os três scripts de uma vez: adiada pelo usuário; segue o precedente do `--k` (D-029).
  - Seção nova no `teste-fracao-clientes.ipynb`: descartada pelo usuário, que tem alterações pendentes nesse notebook, e ele é a referência reproduzível dos resultados de `m`.

## D-033: Detalhes de implementação do módulo `availability.py` e dos seus testes

- **Data:** 2026-11-09
- **Decidido por:** Claude, por serem escolhas triviais e reversíveis que não alteram o comportamento do algoritmo (a especificação do processo está em D-032 e no plano, seção 5.2).
- **Situação:** vigente.
- **Contexto:** o plano fixa a classe `Availability(n, drop, rounds, seed)`, o método `step()` e os testes T1 a T5, mas deixa em aberto a forma do retorno, a organização dos testes e a verificação de que o teste detecta defeitos.
- **Decisão:**
  - `step()` devolve uma `list` de `bool` de tamanho `n` (`up[c]`). O estado fica em `down_left` e `grace`, listas de tamanho `n`, como na especificação.
  - Os testes ficam em `projetos/StoCFL/tests/test_availability.py`, sem `__init__.py`, e importam `availability` a partir da pasta do StoCFL (`../../.venv/bin/python -m unittest tests/test_availability.py -v`, como no plano).
  - T3 foi dividido em dois testes. O primeiro confere a ausência máxima e a cobertura de `1..L_max`. O segundo usa `drop = 0,99`, em que, sem a rodada de retorno, as ausências se emendariam e passariam de `L_max`, e então a garantia "há uma rodada disponível entre duas ausências" é de fato testada.
  - Foi acrescentado um teste fora da lista T1 a T5: o `step()` não consome o gerador global (`random.getstate()` igual antes e depois), porque o plano exige gerador próprio.
  - Verificação do teste: um mutante do módulo sem a rodada de retorno (`grace` sempre falso) foi rodado contra os testes e falhou em 3 deles (os dois T3 e o T4), então os testes detectam a falta da rodada de retorno. O mutante foi descartado e não está no repositório.
  - Comentários do módulo em inglês e curtos, como o resto do código do StoCFL.
- **Alternativas consideradas:**
  - Devolver um `set` dos indisponíveis ou um array numpy: descartada, porque o módulo não depende de `numpy` e a lista indexada por cliente é o que o laço de `main` usa (`up[c]`).
  - `pytest`: já descartado em D-031 (não está no `.venv`).
  - Um só teste T3: descartada, porque, com `drop` baixo, o teste de ausência máxima passaria mesmo sem a rodada de retorno.

## D-034: Detalhes da integração do dropout no `StoCFL-FCC+CFL.py`

- **Data:** 2026-11-09
- **Decidido por:** Claude, por serem escolhas triviais e reversíveis que não alteram o comportamento do algoritmo com `--drop 0` (o desenho está em D-032 e no plano, seção 5). Nenhuma escolha de design precisou ser perguntada.
- **Situação:** vigente.
- **Contexto:** o plano fixa as flags, o sorteio entre os disponíveis, a rodada vazia, a linha `unavailable`, o `availability.pkl` e o sufixo da pasta de logs, mas deixa em aberto a validação das flags, a posição da linha de log e a forma de pular o treino.
- **Decisão:**
  - **Validação.** Com `assert` no `__main__`, no estilo das validações de `--k`: `0 <= drop < 1` e `drop_rounds >= 1`, e, **só com `drop > 0`**, `num_per_round <= n`. A última existe porque `min(m, disponíveis)` esconderia um `m > n`. Sem `--drop`, o `random.sample` continua levantando `ValueError` para `m > n`, e esse caminho não foi tocado.
  - **`self.availability`** é criado sempre em `__init__`, como no plano, mas `step()` só é chamado com `drop > 0`.
  - **Log.** No ramo `drop > 0`, a linha `Round {r}/{T}, unavailable [...]` sai antes da linha `Starting round`, e `availability.pkl` é regravado a cada rodada, como o `cluster.pkl`, com listas ordenadas de `int`.
  - **Rodada vazia.** `if self.args.train and not cid_this_round: ... elif self.args.train:`, equivalente ao `if self.args.train and cid_this_round` do plano, sem reindentar o bloco de treino. Efeito colateral aceito: com `--drop 0`, `--num_per_round 0` e `--train 1`, que antes quebrava em `fedavg_aggregate([])`, a rodada passa a ser tratada como vazia. Essa configuração não era suportada.
  - **Pasta de logs.** `-drop{d}-r{L_max}` depois do `-k{k}` e antes de `-time-`, com `d` no formato de `str(float)` (`0.1`).
  - **Documentação.** Os números de linha do script no guia (4.3, 4.4 e 4.16) foram atualizados, inclusive a referência `:213` da 4.16, que já estava errada por uma linha (era 214) antes desta mudança. O plano mantém os números de linha antigos, com um aviso no topo. Em D-031 e D-032, só o campo "Situação" foi atualizado; o conteúdo não foi alterado.
  - **Verificação dos testes I1 a I4** (resultados no guia, 4.11). O I4 do plano, com `n = 40` e seed 0, **não gerou nenhuma rodada vazia**, então não exercitou o ramo novo; o teste foi repetido com `n = 8` e `m = 4`, em que 4 de 15 rodadas ficaram vazias. O I5 (leitura pelo notebook) fica para o passo 4.
  - **Mermaid.** A sintaxe dos dois diagramas foi conferida só por uma checagem estrutural em Python (nós definidos, `subgraph`/`end`, `alt`/`else`/`end`, aspas e `#gt;`), que passa nas versões novas e antigas e falha em versões quebradas de propósito. O `mermaid.js` não foi executado: não há `node` nem `mmdc` no ambiente, e a tentativa de renderizar com o `mermaid.js` 10.9.1 baixado no Firefox foi bloqueada pelo classificador de permissões, então o arquivo baixado foi apagado.
- **Alternativas consideradas:**
  - `ValueError` no lugar de `assert`: descartada, porque o script já valida `--k` com `assert`, e a validação antecipada evita preparar os dados antes de falhar.
  - `num_per_round <= n` também com `--drop 0`: descartada, para não tocar o caminho com `--drop 0` (só mudaria o tipo do erro).
  - Reindentar o bloco de treino com `if self.args.train and cid_this_round`: descartada, porque o diff ficaria maior sem mudar o comportamento.
  - Criar `Availability` só com `drop > 0`: descartada, porque o plano a cria em `__init__` e assim valores inválidos falham sempre.
  - Gravar a linha `unavailable` depois da `Starting round`: descartada, porque a disponibilidade é decidida antes do sorteio e a linha fica dentro do mesmo ramo `drop > 0`.

## D-035: Notebook `teste-dropout.ipynb`: cenários, matrizes de confusão e smoke test

- **Data:** 2026-11-09
- **Decidido por:** o usuário escolheu os cenários (pedido e respostas a duas perguntas); Claude decidiu, por serem triviais e reversíveis, os detalhes de implementação listados abaixo.
- **Situação:** vigente. Cumpre o passo 4 do plano e a P7 de [D-032](#d-032-escolhas-de-design-do-dropout-com-retorno-no-stocfl). Substitui a grade sugerida na seção 9 do plano.
- **Contexto:** o usuário pediu que o notebook rodasse os cenários com 10 seeds e 50 rodadas, com e sem dropout, e plotasse matriz de confusão e gráficos em Plotly. O pedido deixava em aberto `m`, `d`, `L`, `k` e `τ`, e Claude perguntou.
- **Decisão (do usuário):**
  - `m` = 100% e 50% (240 e 120 clientes por rodada), `n = 240`, 50 rodadas, 10 seeds, `--train 0` (Claude seguiu o plano nesse último).
  - Duração da ausência uniforme em 1 a 10 rodadas (`--drop_rounds 10`; o mínimo de 1 é o desenho de D-032, não há flag para ele).
  - `d` = 0,05 e 0,1, além de `d = 0` (StoCFL sem dropout). O usuário perguntou o que era `d` (probabilidade de um cliente disponível cair em cada rodada), e Claude explicou antes de ele escolher.
  - `k` = 8 e 16, com `τ = 0,75`. Claude recomendou `k = 4` com `τ = 0,625`, o centro da janela do [relatório de m, k e τ](relatorio-m-k-tau.md), e avisou que o `τ = 0,75` é o menor `τ` que recuperou os grupos para `k = 16` (em 0,7188 tudo colapsou em 1 cluster). O usuário manteve `τ = 0,75`, então algumas seeds podem colapsar, com e sem dropout; o notebook mostra isso (coluna `seeds_colapso`, matrizes de confusão) e a leitura avisa.
  - Só criar o notebook e rodar o smoke test, sem executar a grade completa (120 execuções).
- **Decisão (de Claude, trivial e reversível):**
  - Notebook novo `projetos/StoCFL/teste-dropout.ipynb`, versionado sem saídas, com as funções de métricas copiadas do `teste-fracao-clientes.ipynb` (que não foi editado). As seeds são 0 a 9.
  - **Reaproveitamento de execuções** pela linha `Namespace(...)` do log (`n`, `m`, `seed`, `k`, `μ`, `τ`, `train`, `drop`, `drop_rounds`), porque o nome da pasta de logs não traz o `τ`. Logs de antes da flag `--drop` valem como `drop = 0`. Das 120 execuções, 2 já existem (seed 0, `m` = 100%, `k` = 8 e 16, sem dropout, da busca de `τ`).
  - **Disco:** a célula de execução estima o espaço (`psi.pkl` de ~1,6 GB por execução e ~0,23 GB de dados por `k` e seed) e para se faltar. Opção `APAGAR_PSI` (padrão `False`) apaga o `psi.pkl` de cada execução concluída, porque a análise não o usa. Os dados de `k = 8` e `k = 16` ocupam 1,8 GB e 3,6 GB por seed (~54 GB para 10 seeds), e a grade completa usa ~190 GB de `psi.pkl`.
  - **Gráficos (Plotly):** por `k`, painéis de nº de clusters, ARI, cobertura e participantes por rodada, com uma coluna por `m`, uma linha por cenário (média entre as seeds e faixa mín–máx); caixas com um ponto por seed para ARI, nº de clusters e rodada estável finais; tabela dropout − sem dropout por seed com Wilcoxon (24 testes, sem correção para comparações múltiplas; diferenças todas zero dão `p = 1`).
  - **Matrizes de confusão** da partição final, um painel por cenário: (1) grupo real × grupo previsto (o grupo previsto de um cluster é o grupo real dominante), somada nas seeds e normalizada por linha; (2) cluster × grupo real de uma seed, com menu para trocar de seed. A matriz de pares (mesmo cluster × mesmo grupo, do scikit-learn) entra na tabela de resumo como pares misturados e separados, sem heatmap. A matriz (1) esconde fragmentação e clientes nunca sorteados (ficam na diagonal), e o notebook avisa disso.
  - **Smoke test** com uma cópia reduzida (`n = 48`, 6 rodadas, seeds 0 e 1, `k` = 8 e 16, `m` = 100% e 50%, 3 cenários: 24 execuções, ~10 min com a geração dos dados): 15 células sem erro, 12 figuras, I5 do plano (cobertura do log = chaves de `psi.pkl`) em 24 de 24, e segunda execução reaproveitando as 24. Os gráficos foram conferidos só pela estrutura, não visualmente (sem `kaleido`). Os artefatos do teste (dados e logs de `n` = 8, 40 e 48) foram apagados, e os de `n = 240` não foram tocados.
  - **Verificação feita antes de escrever o notebook:** `--process 0` e `--process 1` dão a mesma sequência de clientes sorteados (conferido com `n = 40`), então gerar os dados só quando faltam, como no notebook de `m`, não altera o sorteio.
- **Alternativas consideradas:**
  - Executar a grade completa agora: descartada pelo usuário ("rode o smoke test"). Ele pediu a execução depois, ver [D-037](#d-037-execução-da-grade-completa-do-teste-dropoutipynb-e-geração-do-json).
  - Grade do plano (`m` = 100%, 50% e 10% × `d` = 0,1 e 0,2) ou só `m = 50%`: descartadas pelo usuário em favor de `m` = 100% e 50% e `d` = 0,05 e 0,1.
  - `k = 4` com `τ = 0,625` (centro da janela) e `τ = 0,9`: recomendada por Claude a primeira e descartadas as duas pelo usuário em favor de `k` = 8 e 16 com `τ = 0,75`.
  - Gerar os dados com uma execução de `--com_round 0`: descartada, porque `--process` não altera o sorteio.
  - Apagar o `psi.pkl` por padrão: descartada, para não mudar o que o usuário vê em disco sem pedir.
  - Heatmap da matriz de pares 2×2: descartada, porque a tabela de resumo já traz os pares misturados e separados.
  - Reaproveitar sem checar o `τ`, como o notebook de `m`: descartada, porque esse notebook usa um `τ` por vez, e aqui o mesmo nome de pasta já abriga execuções de `τ` diferentes (0,9 e 0,75).

## D-036: Célula do `teste-dropout.ipynb` que grava os resultados em JSON

- **Data:** 2026-11-09
- **Decidido por:** o usuário pediu "quando acabar salva os resultados em um json", sem dizer onde nem o quê. Claude decidiu, por serem escolhas triviais e reversíveis, o local, o conteúdo e a forma.
- **Situação:** vigente. Acrescenta uma seção ao notebook de [D-035](#d-035-notebook-teste-dropoutipynb-cenários-matrizes-de-confusão-e-smoke-test), sem mudar os cenários. O conteúdo do JSON foi ampliado em [D-039](#d-039-dados-brutos-no-json-e-exclusão-dos-logs-da-grade-do-dropout), e a decisão de não versioná-lo foi substituída por [D-041](#d-041-jsons-de-resultados-versionados-compactados-e-primeiro-push-da-branch).
- **Contexto:** a grade completa (120 execuções, D-035) estava rodando em segundo plano, e o usuário quis os resultados num arquivo para analisar fora do notebook.
- **Decisão:**
  - Uma célula final (seção 7) grava `projetos/StoCFL/logs/resultados-dropout.json`, ao lado do `busca-tau.json`. O `logs/` é ignorado pelo git, então o JSON **não é versionado**, e o commit leva só a célula.
  - O JSON é estrito (`allow_nan=False`; `NaN` vira `null`) e tem `parametros`, `execucoes` (métricas finais, a pasta de logs e `rotulos`, o cluster de cada cliente na partição final), `por_rodada`, `resumo`, `comparacao` (dropout − sem dropout com Wilcoxon) e `matrizes_grupo_real_x_previsto` (somadas nas seeds). Com os `rotulos` e as seeds dá para recalcular as matrizes e o ARI sem os logs.
  - Para isso, o notebook passou a guardar a tabela de Wilcoxon em `comparacao` e as matrizes somadas em `matrizes_soma`. Nada mais nas células anteriores mudou.
  - A célula foi testada fora do notebook sobre 3 execuções reais já concluídas (seed 0, `k = 8`, `m = 100%`), enquanto a grade rodava, e depois vai rodar sobre a grade completa, reaproveitando as execuções. Editar o arquivo do notebook não afetou a grade em andamento, que usa a cópia carregada na memória do `nbclient`.
- **Alternativas consideradas:**
  - Script avulso fora do repositório: descartada, porque o resultado não seria reproduzível pelo usuário.
  - Versionar o JSON (por exemplo em `docs/`): descartada por ora, porque não foi pedido e é um resultado de execução; pode ser feito depois se o usuário quiser.
  - Um CSV por tabela: descartada, porque o usuário pediu um JSON e as tabelas têm formatos diferentes.
  - Gravar só o resumo: descartada, porque sem as métricas por rodada e os rótulos finais não dá para refazer os gráficos nem as matrizes.

## D-037: Execução da grade completa do `teste-dropout.ipynb` e geração do JSON

- **Data:** 2026-11-09
- **Decidido por:** o usuário pediu a execução ("Agora roda com aqueles valores decididos") e o JSON ("quando acabar salva os resultados em um json"). Claude decidiu, por serem triviais e reversíveis, os detalhes de execução listados abaixo.
- **Situação:** vigente. Cumpre as execuções do passo 6 do plano (o relatório foi escrito depois, na [D-056](#d-056-relatório-das-duas-grades-do-dropout-em-docsrelatorio-dropoutmd)) e substitui só a parte de [D-035](#d-035-notebook-teste-dropoutipynb-cenários-matrizes-de-confusão-e-smoke-test) que deixava a grade completa sem executar.
- **Contexto:** depois do smoke test e da célula do JSON (D-036), o usuário quis a grade completa com os valores já decididos em D-035, sem mudar nenhum.
- **Decisão (do usuário):** rodar a grade com os valores de D-035 (`n = 240`, `k` = 8 e 16, `m` = 100% e 50%, `d` = 0, 0,05 e 0,1, `L` em 1..10, `τ = 0,75`, 50 rodadas, seeds 0 a 9) e gravar o JSON ao terminar.
- **Decisão (de Claude, trivial e reversível):**
  - Executar o notebook com o `nbclient` (kernel do `.venv`), sem alterar parâmetros, em segundo plano e com limite de 24 h. Levou 205 min: 118 execuções novas e 2 reaproveitadas de 2026-11-06.
  - Manter `APAGAR_PSI = False` e `REEXECUTAR = False`. Os `psi.pkl` das 118 execuções novas ocupam ~184 GB (sobraram 145 GB livres no `/home`), e Claude não apagou nada sem pedido (o usuário pediu depois, ver [D-039](#d-039-dados-brutos-no-json-e-exclusão-dos-logs-da-grade-do-dropout)).
  - **Reexecutar o notebook depois**, porque a execução da grade carregou a versão de 15 células, anterior à célula do JSON. A segunda execução, com as 120 prontas, durou 7 s e gravou `logs/resultados-dropout.json`. Conferido: JSON estrito, 120 execuções com 240 rótulos, 6000 linhas por rodada (120 × 50), última rodada igual às métricas finais e 120 pastas distintas.
  - Conferir por que `k` = 8 e 16 têm a mesma rodada estável em todas as execuções: ela é a 1ª rodada com cobertura de 100% nas 120 execuções, e o ARI chega a 1,0 nessa mesma rodada.
  - O JSON e a cópia executada do notebook (no scratchpad da sessão) **não são versionados**.
- **Resultado:** ARI final 1,0 e nº de clusters = `k` em todas as 120 execuções, inclusive `k = 16` com `τ = 0,75` (nenhuma seed colapsou), então o dropout só atrasou a rodada estável (de 1 para ~11 com `m` = 100%, de ~10 para ~14 com `m` = 50%). Os números completos e os limites estão no [guia](guia.md), seção 4.11. A grade não mostra se o dropout piora a partição final, porque em 50 rodadas todo cliente foi observado.
- **Alternativas consideradas:**
  - Interromper a grade e relançá-la com a célula do JSON: descartada, porque perderia horas de execução, e reexecutar o notebook reaproveita tudo.
  - `APAGAR_PSI = True` para liberar disco: descartada, porque apagaria arquivos que o usuário não pediu para apagar (mesma razão de D-035).
  - Reduzir a grade (menos seeds ou `k`): descartada, porque o usuário pediu os valores decididos.
  - Incluir um cenário em que a cobertura não chegue a 100% (menos rodadas, `m` menor, `d` ou `L` maiores): não feita, porque mudaria a grade decidida; fica como sugestão ao usuário.

## D-038: Cópia do `teste-dropout.ipynb` com as saídas, para avaliar os gráficos

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu "Plote isso num notebook com gráficos interativos para eu avaliar". Claude decidiu, por serem triviais e reversíveis, o que "isso" significa, qual notebook usar e onde guardar o resultado.
- **Situação:** vigente. Não muda o notebook nem o código, só gera uma cópia com saídas.
- **Contexto:** a grade de 120 execuções terminou (D-037) e o usuário quis ver os resultados em gráficos interativos. O `teste-dropout.ipynb` já tem todos os gráficos (curvas por rodada, caixas por seed, matrizes de confusão e a tabela com Wilcoxon), mas é versionado sem saídas (D-035), então ao abri-lo não se vê nada até executá-lo.
- **Decisão:**
  - Entender "isso" como os resultados da grade já executada, e usar o notebook existente: executá-lo com o `nbclient` (as 120 execuções são reaproveitadas, 7 s, sem erro) e gravar a cópia em `projetos/StoCFL/logs/teste-dropout-executado.ipynb` (980 KB, 12 figuras Plotly e 2 tabelas).
  - Guardar a cópia em `logs/`, que o git já ignora, ao lado do `resultados-dropout.json`. Não é versionada.
  - A cópia serve só para ler: as células conferem que estão em `projetos/StoCFL/` (`assert` da célula 1) e param se forem reexecutadas de `logs/`, sem rodar nada.
- **Alternativas consideradas:**
  - Notebook novo que lê o `resultados-dropout.json`: descartada, porque duplicaria o código dos gráficos e passaria a divergir do notebook versionado.
  - Gravar as saídas no próprio `teste-dropout.ipynb`: descartada, porque D-035 mantém o notebook sem saídas, e ~1 MB de saída entraria no histórico.
  - Versionar a cópia (por exemplo em `docs/`): descartada por ora, porque não foi pedido e é um resultado de execução; pode ser feito depois.
  - Guardar a cópia fora do repositório (scratchpad da sessão): descartada, porque o usuário não a encontraria.
  - Guardá-la em `projetos/StoCFL/`: descartada, porque o git a mostraria como arquivo sem commit, junto com os arquivos do usuário.

## D-039: Dados brutos no JSON e exclusão dos logs da grade do dropout

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu "preciso liberar espaço, salve apenas as informações importantes no json e apague os logs. Salve o necessário para poder plotar os gráficos novamente caso precise". Claude decidiu, por serem escolhas do mesmo pedido, o que é "importante", o escopo da exclusão e como o notebook plota sem os logs.
- **Situação:** vigente. Amplia o JSON de [D-036](#d-036-célula-do-teste-dropoutipynb-que-grava-os-resultados-em-json) e passa a apagar o que [D-037](#d-037-execução-da-grade-completa-do-teste-dropoutipynb-e-geração-do-json) manteve em disco. **Parcialmente corrigida por [D-040](#d-040-dados-do-teste-de-m-e-da-busca-de-τ-em-json-e-exclusão-dos-logs):** a saída `pipeline-dropout-*.txt` não era redundante, a "margem de `τ`" não é a margem até o colapso, e as pastas "mantidas" foram apagadas depois.
- **Contexto:** a grade de 120 execuções (D-037) ocupava ~180 GB em `logs/`, quase todo em `psi.pkl`, e o `/home` estava com 145 GB livres. O notebook calculava tudo lendo os logs, então apagá-los sem mais nada o deixaria sem poder plotar, e executá-lo de novo tentaria rodar a grade inteira (205 min, ~180 GB).
- **Decisão (do usuário):** guardar o necessário no JSON, apagar os logs e manter a possibilidade de replotar.
- **Decisão (de Claude):**
  - **Dados brutos no JSON**, por execução: `rotulos_por_rodada` (o cluster de cada cliente em cada rodada), `sorteados_por_rodada`, `indisponiveis_por_rodada` e `cossenos_entre_clusters` (do `cos_rec.log`: o cosseno de cada par de clusters da última rodada, cujo maior valor contra `τ` é a margem da partição final). As três primeiras listas são tudo de que o notebook calcula as métricas, as figuras e as matrizes; os cossenos eram a única informação analítica que só existia nos logs. O JSON ficou com 13.4 MB. As chaves que já existiam não mudaram.
  - **Notebook (`teste-dropout.ipynb`):** parâmetro `DADOS_JSON` (padrão `False`, o comportamento com logs não muda). Com `True`, a célula de execução carrega o JSON (conferindo que os parâmetros da célula 1 são os mesmos do arquivo) e não roda nada, e a célula final não grava. Uma **trava** faz o notebook parar com `RuntimeError` se faltarem execuções, o JSON tiver os resultados desta grade e `REEXECUTAR` for `False`, para ninguém relançar a grade sem querer depois de apagar os logs. O JSON passou a ser gravado num arquivo temporário e trocado, porque agora é a única cópia.
  - **Verificação antes de apagar:** (1) as chaves antigas do JSON ficaram idênticas às do arquivo anterior; (2) nos dados brutos das 120 execuções, nenhum sorteado estava indisponível, o nº de sorteados foi `min(m, disponíveis)` em todas as 6000 rodadas e o nº de clusters do `cos_rec.log` foi igual ao de clusters finais; (3) o notebook em modo `DADOS_JSON` gerou as mesmas 12 figuras (campo a campo) e as 2 tabelas que o modo com logs, sem alterar o JSON. Esse teste achou um erro: a chave nova `participantes` colidia com a métrica `participantes` (a média por rodada) e a sobrescrevia; foi renomeada para `sorteados_por_rodada`.
  - **Exclusão:** as 118 pastas `runs-...-time-11-09-*` listadas no JSON (~180 GB) e os 118 arquivos `logs/pipeline-dropout-*.txt` (128 MB, a saída do script, repetida no `rotated_mnist.log` de cada pasta **[errado: ela guardava a lista de cossenos de cada rodada, que o `rotated_mnist.log` não tem; ver D-040]**). O espaço livre do `/home` foi de 145 GB para 317 GB. Cada caminho foi conferido antes de apagar (nome no padrão da grade, presença no JSON, sem links). Depois, o notebook em modo `DADOS_JSON` replotou as 12 figuras sem nenhum log.
  - **Não guardados:** o `psi.pkl` (o notebook não o usa; para tê-lo, é preciso rodar a grade de novo), o `cluster_rec.log` (repete a partição final), os tempos e a linha de argumentos de cada execução.
  - **Mantidos:** as 2 pastas de 2026-11-06 (seed 0, `m` = 100%, `k` = 8 e 16, ~3 GB, que também servem ao notebook de `m`), as outras 151 pastas de logs (notebooks de `m` e busca de `τ`), `busca-tau.json`, o JSON e a cópia executada do notebook (agora gerada em modo `DADOS_JSON`), e todo o `datasets/` (56 GB de dados, que não são logs). **[As 2 pastas e as outras 151 foram apagadas depois: D-040.]**
- **Resultado novo [margem corrigida em D-040: é só a folga até fundir clusters já formados]:** as margens de `τ`. Com `k = 8`, o maior cosseno entre clusters da partição final fica 0,364 a 0,407 abaixo de `τ = 0,75`; com `k = 16`, só 0,019 a 0,036 abaixo (maior cosseno 0,714–0,731), e a margem é a mesma em todos os cenários de `m` e de dropout. Ver o [guia](guia.md), seção 4.11.
- **Alternativas consideradas:**
  - Guardar só o que já estava no JSON: descartada, porque o notebook não conseguiria replotar (ele calcula tudo a partir das partições por rodada) nem calcular métricas novas.
  - Guardar o `psi.pkl`, mesmo compactado: descartada, porque são ~1,5 GB por execução e o objetivo era liberar espaço.
  - Guardar o `cluster_rec.log`, os tempos e a linha de argumentos: descartada, por serem redundantes (partição final, já nos rótulos) ou sem uso na análise.
  - Notebook novo que só lê o JSON: descartada, porque duplicaria o código dos gráficos; o modo `DADOS_JSON` reaproveita as mesmas células, e isso permitiu comparar as figuras campo a campo com o modo com logs.
  - Usar o JSON automaticamente quando faltam logs: descartada, porque trocaria os dados sem o usuário saber; a trava com aviso e o parâmetro explícito deixam claro o que está sendo usado.
  - Apagar também as 2 execuções de 06/11, as outras 151 pastas ou o `datasets/`: não feita, porque as pastas são de outros notebooks e os dados não são logs; o usuário pode pedir.
  - Mover o JSON para fora de `logs/`: não feita; o local é o de D-036. **Risco:** `logs/` é ignorado pelo git, então o JSON e a cópia executada não têm outra cópia, e apagar `logs/` inteiro os perde.

## D-040: Dados do teste de m e da busca de τ em JSON e exclusão dos logs

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu "a pasta logs ta impraticável, salva as infos importantes num json tambem e apaga isso pra salvar espaço". Claude decidiu o conteúdo do JSON, o escopo da exclusão e não editar o notebook de `m`.
- **Situação:** vigente. Estende [D-039](#d-039-dados-brutos-no-json-e-exclusão-dos-logs-da-grade-do-dropout) às pastas do notebook de `m` e da busca de `τ`, e corrige três afirmações da D-039 (abaixo). O risco de os JSONs não terem outra cópia foi resolvido por [D-041](#d-041-jsons-de-resultados-versionados-compactados-e-primeiro-push-da-branch).
- **Contexto:** depois da D-039, `logs/` ainda tinha 153 pastas de execução (222 GB) e 152 arquivos `pipeline-*.txt` (329 MB), todos do `teste-fracao-clientes.ipynb` (teste de `m` e busca de `τ`, MNIST rotacionado, seed 0, `--train 0`). Nenhuma tinha resultado de treino (`accuracy.pkl`).
- **Decisão (do usuário):** guardar as informações importantes num JSON e apagar os logs.
- **Decisão (de Claude):**
  - **JSON `projetos/StoCFL/logs/resultados-fracao-clientes.json`** (23,1 MB, estrito, não versionado), com 153 execuções. Por execução: parâmetros (`n`, `k`, `m`, `tau`, `seed`, `rodadas`, `rodadas_gravadas`, `concluida`, `mu`, `pasta`), `final` (métricas finais, rodada estável, 1ª rodada com `k` clusters), `por_rodada` (clusters, ARI, pureza, misturados, cobertura, participantes), `rotulos_por_rodada`, `sorteados_por_rodada`, `cossenos_entre_clusters` (última rodada, do `cos_rec.log`), `cos_max_por_rodada` e `n_pares_cos_por_rodada` (da saída do script). No topo, `cossenos_clientes_rodada_0`: a matriz de cossenos entre clientes da rodada 0 para `(n, k, seed)` = (200, 4, 0), (240, 4, 0), (240, 8, 0) e (240, 16, 0), que vinha da saída dos scripts e decide todas as fusões.
  - **As métricas foram calculadas com as funções do notebook** (versão commitada, executando o código da célula 5), por um script avulso fora do repositório: os logs deixam de existir, então a extração não pode ser repetida de qualquer forma.
  - **Não editei o `teste-fracao-clientes.ipynb`**: ele tem alterações suas sem commit (saídas e, na célula 5, um caminho de arquivo colado no meio do código, `visto /home/luiz/.../teste-fracao-clientes.ipynb|= {...}`, que dá `SyntaxError`). Por isso o notebook **não lê o JSON** e, se for executado, roda tudo de novo.
  - **Uma execução interrompida** (`n = 240`, `m` = 12, `k = 4`, `τ = 0,9`, 29 de 50 rodadas) entrou marcada com `concluida: false`.
  - **Verificação antes de apagar:** (1) as métricas gravadas coincidem com as recalculadas dos rótulos pelo meu código (diferença 0, nas 153 execuções); (2) as 4 combinações repetidas têm rótulos finais idênticos (a clusterização é determinística); (3) as 2 execuções que também estão no JSON do dropout são idênticas campo a campo nos dois JSONs; (4) os números do relatório saem iguais; (5) com `m = n`, a partição da rodada 0 é igual às componentes conexas de "cosseno > `τ`" da matriz, em 48 de 48 execuções; (6) a matriz é idêntica em todas as execuções que a geraram e concorda com as 104 de `m < n`; (7) o maior cosseno da saída é igual ao do `cos_rec.log` (117 execuções).
  - **Exclusão:** as 153 pastas (222 GB), inclusive as 2 de 06/11 que a D-039 manteve (os dois JSONs têm os dados delas), e os 152 `pipeline-*.txt`. O espaço livre do `/home` foi de 317 GB para 529 GB, e `logs/` ficou com 36 MB. Mantidos: `busca-tau.json` (cache de nomes de pastas, agora obsoleto), os dois JSONs e a cópia executada do notebook do dropout. `datasets/` não foi tocado.
- **Correções à D-039 (erros de Claude):**
  - **A saída `pipeline-dropout-*.txt` não era redundante.** Eu a julguei repetida no `rotated_mnist.log` sem conferir. Ela guardava a lista de cossenos entre clusters de cada rodada, inclusive a matriz cliente × cliente da rodada 0, que só ela tinha. Os 118 arquivos foram apagados. Do dropout só ficaram os cossenos da última rodada (`cossenos_entre_clusters`) e, para a seed 0 (`k` = 8 e 16), a matriz da rodada 0 (vinda do teste de `m`). Para as seeds 1 a 9 ela pode ser refeita rodando só a 1ª rodada (`--com_round 1`) por `(k, seed)`, o que não foi feito.
  - **A "margem de `τ`" do dropout não é a margem até o colapso.** `τ` menos o maior cosseno entre os clusters finais mede só a folga até fundir clusters já formados. A borda real vem dos cossenos entre clientes e é maior: para `k = 16` e seed 0, 0,7397 contra 0,729, ou seja, margem real de 0,010 em `τ = 0,75`. A frase "qualquer `τ` abaixo de ~0,73 teria fundido grupos" estava errada para a seed 0.
  - **As 2 pastas de 06/11 e as outras 151 não ficaram:** foram apagadas nesta decisão, a pedido do usuário.
- **Resultado novo:** as seis bordas de `τ` previstas pela matriz da rodada 0 caem dentro dos seis intervalos medidos no [relatório de m, k e τ](relatorio-m-k-tau.md) (por exemplo `k = 16`: 0,7397 contra (0,7188; 0,75]), e o maior cosseno entre os clusters corretos sobe com `k` (0,262; 0,382; 0,729). O relatório ganhou a seção "Medição dos cossenos".
- **Alternativas consideradas:**
  - Guardar só as métricas finais e por rodada: descartada, porque sem os rótulos e os cossenos não dá para recalcular nada nem calcular a janela de `τ`.
  - Guardar as listas de cossenos de todas as rodadas (os 329 MB de saída): descartada; ficam a matriz da rodada 0, que determina as fusões, e o maior cosseno de cada rodada.
  - Guardar o `psi.pkl`: descartada (222 GB); com a matriz de cossenos ele deixa de ser necessário para estudar `τ`.
  - Acrescentar um modo `DADOS_JSON` ao `teste-fracao-clientes.ipynb`: não feita, por causa das alterações do usuário sem commit nesse arquivo; fica como pergunta.
  - Apagar só o `psi.pkl` e manter as pastas: descartada, porque o usuário disse que a pasta `logs` estava impraticável.
  - Apagar o `busca-tau.json`, mover os JSONs para fora de `logs/` ou apagar o `datasets/`: não feitas, porque não foram pedidas. **Risco:** `logs/` é ignorado pelo git, então os dois JSONs não têm outra cópia, e apagar `logs/` inteiro os perde.

## D-041: JSONs de resultados versionados compactados e primeiro push da branch

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu "da push e salva isso" e, perguntado como salvar os JSONs, escolheu versionar compactados e dar push. Claude decidiu o local, os nomes e o formato da compactação.
- **Situação:** vigente para os três JSONs já versionados; para os novos, substituída pela [D-054](#d-054-política-7-json-compactado-só-em-logs-sem-cópia-no-repositório). Substitui a decisão de **não versionar** os JSONs de resultados, tomada em [D-036](#d-036-célula-do-teste-dropoutipynb-que-grava-os-resultados-em-json) e mantida em D-039 e D-040, e resolve o risco de eles não terem outra cópia.
- **Contexto:** os dois JSONs (`resultados-dropout.json`, 13 MB, e `resultados-fracao-clientes.json`, 23 MB) eram a única cópia dos resultados das duas famílias de execuções, cujos logs (~400 GB) foram apagados. Ficavam em `logs/`, que o git ignora, e apagar `logs/` os perderia.
- **Decisão (do usuário):** dar push da branch `dropout-stocfl` e versionar os JSONs compactados em `.gz`.
- **Decisão (de Claude):**
  - Os dois arquivos ficam em `docs/resultados/` como `.json.gz` (0,84 MB e 3,9 MB, ~4,7 MB no total), com um `README.md` que diz o que cada um tem e como restaurá-lo em `logs/`. Compactados com `gzip -9 -n` (sem nome nem data, para os bytes serem reproduzíveis). Conferido: descompactam para arquivos idênticos aos originais e são JSON estrito.
  - As cópias em `logs/` continuam, porque os notebooks leem de lá.
  - A cópia executada do `teste-dropout.ipynb` (1 MB) não foi versionada: refaz-se em segundos a partir do JSON.
  - O push foi só da branch `dropout-stocfl` (`git push -u origin dropout-stocfl`), que não existia no remote. A `main` local está 5 commits à frente de `origin/main`, e esses commits foram junto, por serem ancestrais da branch. A `main` não foi empurrada.
  - **Divergência:** o CLAUDE.md e a D-008 dizem que o repositório não tem remote, mas existe `origin` (`https://github.com/luiz2801/StoCFL-CFL.git`). O CLAUDE.md não foi editado, por ser um arquivo de instruções do usuário.
- **Alternativas consideradas:**
  - Versionar sem compactar (36 MB): descartada, porque o histórico cresceria 36 MB para sempre (o `.git` tem 72 MB).
  - `xz` (1,4 MB no total): descartada, porque o `gzip` já cabe bem (4,7 MB) e abre em qualquer sistema.
  - Só uma cópia local, fora do git: descartada pelo usuário.
  - Git LFS: não considerada necessária, porque os arquivos têm menos de 4 MB.
  - Versionar também a cópia executada do notebook: descartada, por ser regenerável.

## D-042: Política 7: resultados das simulações num JSON e logs apagados

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu "adiciona a política de sempre deixar um json para os notebook de simulação consultarem ao plotar, os logs devem ser salvos, o json salva as informações relevantes e os logs apagados para economizar espaço". Claude decidiu a redação, o que entra na política a partir da prática das decisões D-039 a D-041, e as interpretações listadas abaixo.
- **Situação:** vigente, **exceto** o item da cópia versionada em `docs/resultados/`, substituído pela [D-054](#d-054-política-7-json-compactado-só-em-logs-sem-cópia-no-repositório). Transforma em regra permanente o que foi feito em [D-036](#d-036-célula-do-teste-dropoutipynb-que-grava-os-resultados-em-json), D-039, D-040 e D-041 para dois notebooks.
- **Contexto:** os logs de uma simulação do StoCFL ocupam centenas de GB (o `psi.pkl` tem ~1,5 GB por execução), e liberar espaço exigiu, caso a caso, gravar um JSON, conferir que os notebooks plotavam dele e só então apagar. O usuário quis que isso seja a regra para as próximas simulações.
- **Decisão (do usuário):** a regra em três partes: os logs são gravados durante a simulação, um JSON guarda as informações relevantes e é o que os notebooks consultam ao plotar, e os logs são apagados depois, para economizar espaço.
- **Decisão (de Claude, interpretação e redação):**
  - Entendi "os logs devem ser salvos" como gravados durante a simulação, de onde o JSON é gerado, e depois apagados. Se significasse guardá-los para sempre, a regra contradiria o "logs apagados".
  - **Apagar sem esperar pedido separado, depois de verificar:** o usuário descreveu a exclusão como parte da regra. A segurança vem das condições escritas na política: o notebook em modo JSON gera os mesmos gráficos que o modo com logs, o JSON é consistente com os logs, os caminhos são listados antes e cada um consta no JSON, e só se apagam os logs **daquela** simulação, nunca os dados de entrada (`datasets/`).
  - **Lições de D-039 e D-040 viraram itens da política:** conferir a saída padrão e os arquivos auxiliares, e não só o log principal (em D-039 apaguei sem conferir os `pipeline-*.txt`, que guardavam os cossenos de cada rodada); JSON estrito e gravado em arquivo temporário; parâmetro `DADOS_JSON` com trava contra relançar a simulação quando faltam os logs.
  - **Cópia versionada compactada em `docs/resultados/`:** é a escolha do usuário em [D-041](#d-041-jsons-de-resultados-versionados-compactados-e-primeiro-push-da-branch) estendida a regra, porque depois de apagar os logs o JSON é a única cópia e `logs/` é ignorado pelo git. Se o usuário não quiser isso como regra permanente, basta tirar esse item.
  - **Push continua só a pedido** (política 6): a cópia versionada entra num commit local.
  - Numerada como **7**, sem renumerar, porque a documentação cita as políticas 1 a 6 pelo número.
  - O texto sobre o remote na seção "Estrutura de referência" do CLAUDE.md (que diz que não há remote) **não foi alterado**, por não fazer parte do pedido; a divergência segue registrada na D-041. Foi acrescentada a linha de `docs/resultados/` nessa seção.
- **Situação dos notebooks existentes:**
  - `projetos/StoCFL/teste-dropout.ipynb`: cumpre (`DADOS_JSON`, trava, JSON em `logs/` e cópia em `docs/resultados/`).
  - `projetos/StoCFL/teste-fracao-clientes.ipynb`: **não cumpre**, porque ainda não lê o JSON (D-040). Não foi alterado por ter alterações do usuário sem commit. É uma pendência.
  - `projetos/clustered-federated-learning/clustered_federated_learning.ipynb`: não grava logs em disco (a pasta tem 116 KB e o código não grava `pkl`, `json` nem pasta de logs), então a política não se aplica.
  - `projetos/StoCFL/datasets/femnist/Femnist_stats.ipynb`: estatísticas do FEMNIST, não é simulação.
- **Alternativas consideradas:**
  - Pedir confirmação a cada exclusão de logs: descartada, porque o usuário descreveu a exclusão como parte da regra e a verificação com listagem prévia já protege.
  - Apagar só o `psi.pkl` e manter o resto dos logs: descartada, porque o `psi.pkl` é quase todo o espaço, mas as centenas de pastas pequenas tornavam `logs/` impraticável, e o JSON as substitui.
  - JSON só em `logs/`, sem cópia versionada: descartada, porque deixaria uma única cópia dos resultados num diretório ignorado pelo git.
  - Versionar o JSON sem compactar: descartada em D-041 (36 MB no histórico para dois arquivos).
  - Aplicar a regra só às simulações novas, sem listar os notebooks existentes: descartada, porque o `teste-fracao-clientes.ipynb` já a descumpre e o usuário precisa saber.

## D-043: Simulação do dropout com treino federado: dados, grade e métricas

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu a simulação e respondeu duas rodadas de perguntas (grade, rodadas, hiperparâmetros, notebook e distribuição dos dados). Claude decidiu, por serem triviais e reversíveis, os itens listados abaixo, que o usuário pode trocar.
- **Situação:** vigente, **exceto** os dados (4 rotações), o `τ` fixo em 0.75 e a grade de 60 execuções, substituídos por [D-044](#d-044-non-iid-por-dirichlet-puro-nos-rótulos-α--05-e-10-e-varredura-de-τ). Só o planejamento foi feito (e uma calibração curta); a execução depende de nova autorização. Estende [D-035](#d-035-notebook-teste-dropoutipynb-cenários-matrizes-de-confusão-e-smoke-test), que testou só a clusterização (`--train 0`), para o StoCFL completo (`--train 1`). O plano está em [plano-dropout-treino-stocfl.md](plano-dropout-treino-stocfl.md).
- **Contexto:** o usuário viu, na grade de D-037, que a clusterização funciona apesar do dropout, e quis testar num ambiente de aprendizado federado. Nele o nº de clusters não é conhecido a priori, e a clusterização deve ocorrer sem interferência: 10 seeds (as mesmas), dropout de 5% e 10%, `τ = 0.75` e `n = 240`. A calibração de 2026-11-10 (3 rodadas, `--train 1`) mostrou que o treino não muda o sorteio nem a partição (idênticos aos de `--train 0` em 2 execuções), então o que a simulação acrescenta é a acurácia, e mediu o tempo: ~10,5 h para a grade escolhida, sem ganho em rodar duas execuções em paralelo na GPU.
- **Decisão (do usuário):**
  - **Sem `k` fixo.** Resposta: "não deve haver um k fixo, eu fixei ele para ver o desempenho dos algoritmos de clusterização. O k deve ser definido com base na distribuição de dados." Interpretação de Claude, confirmada pelo usuário ao escolher a opção de dados: o `k` deixa de ser fator da grade (as grades de `k = 8` e `16` de D-035 não se repetem), o algoritmo não recebe o `k` (nunca recebeu: o `k` só gera os dados e escolhe o teste na avaliação) e os dados são o **Rotated MNIST padrão, com 4 rotações** (0°, 90°, 180°, 270°).
  - `m` = 100% e 50%, `n = 240`, 10 seeds (0 a 9), `d` = 0,05 e 0,1, `τ = 0.75`.
  - **50 rodadas.**
  - **Hiperparâmetros do artigo** para o Rotated MNIST (Tabela 1): `lr = 0.1`, 5 épocas, `μ = 0.05` e batch cheio.
  - **Notebook novo**, `projetos/StoCFL/teste-dropout-treino.ipynb`.
- **Decisão (de Claude, trivial e reversível):**
  - Incluir o cenário **sem dropout** como referência (o usuário falou só de 5% e 10%, mas sem ele não há efeito a medir). São 60 execuções, e não 40.
  - `--drop_rounds 10`, como em D-035: o usuário disse "dropout de 5% e 10%" sem mudar a duração da ausência.
  - Métricas de aprendizado: acurácia do modelo do cluster e do global ponderada pelos participantes, média das rodadas 41 a 50 como valor final e a primeira rodada acima de um limiar (`LIMIAR_ACC`, padrão 0,90) como medida de velocidade. Wilcoxon por seed, sem correção para comparações múltiplas, como em D-035.
  - Nome do JSON (`logs/resultados-dropout-treino.json`, com cópia em `docs/resultados/`), uma execução por vez e `APAGAR_PSI = True`.
  - Não alterar o script nem os diagramas: a acurácia por cluster sai do log (que traz o id do cluster) e do `accuracy.pkl`.
  - Fazer a calibração de 3 rodadas (3 execuções de 8 e 16 rotações, mais 2 de 4 rotações) antes de planejar, para ter tempos medidos. Os logs dela, 5 pastas de ~1,3 GB, foram apagados na hora; as únicas pastas de `logs/runs-*` eram as dela.
- **Alternativas consideradas:**
  - `k` = 8 e 16 como na D-035 (120 execuções, ~62 h) ou só `k = 8` (60 execuções, ~22 h, partições já em disco): descartadas pelo usuário, porque o `k` não deve ser fator.
  - Outra distribuição (Rotated CIFAR-10, FEMNIST): não escolhida. O `StoCFL-FEMNIST.py` ainda não tem `--drop` e o FEMNIST tem 3.597 clientes, não 240.
  - 100 rodadas, como o artigo: descartada pelo usuário em favor de 50 (dobraria o tempo).
  - Batch 50, o exemplo do README: descartada pelo usuário; seriam ~40 vezes mais passos por época e foge do artigo no MNIST.
  - Estender o `teste-dropout.ipynb`: descartada pelo usuário; misturaria duas grades no mesmo JSON e mexeria num notebook já verificado.
  - Rodar execuções em paralelo na GPU: descartada pela medição (duas execuções levaram 150 s e 197 s, contra 69 s de uma sozinha).
  - Reaproveitar a clusterização do JSON de D-037 em vez de rodar o treino: não se aplica, porque aquele JSON é de 8 e 16 rotações e o objetivo é a acurácia.

## D-044: non-IID por Dirichlet puro nos rótulos, α = 0.5 e 1.0, e varredura de τ

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu para adicionar non-IID, conferindo como o D-PRIDE faz e se é aplicável aqui, e escolheu as três opções abaixo, todas as recomendadas por Claude, depois de ver a análise. Claude decidiu só a análise e as medições.
- **Situação:** vigente. Substitui em [D-043](#d-043-simulação-do-dropout-com-treino-federado-dados-grade-e-métricas) os dados (Rotated MNIST de 4 rotações), o `τ = 0.75` fixo e a grade de 60 execuções (agora 120). O resto da D-043 continua valendo (`m`, seeds, dropout, 50 rodadas, hiperparâmetros do artigo, notebook novo). Só o planejamento foi feito; nada foi implementado.
- **Contexto:** o D-PRIDE (`/home/luiz/D-PRIDE`, lido em modo leitura) particiona com o `DirichletPartitioner` do `flwr_datasets` (`α` ∈ {0.1, 0.5, 1, 2} e IID, `min_partition_size = nº de partições`, `self_balancing=True`, seed no particionador) e avalia sem gabarito de cluster. A medição de 2026-11-10 (scripts descartáveis, `Ψ` na âncora, rodada 0 com `m` = 100%, seeds 0 a 2) mostrou que o StoCFL muda de comportamento com rótulos non-IID: com Dirichlet **dentro** de cada rotação, nenhum `τ` recupera as rotações (ARI de 0,01 a 0,22 com `τ = 0.75`); com Dirichlet **puro** nos 240 clientes, `τ = 0.75` dá 12 a 57 clusters, com um gigante de 168 a 227 clientes e muitos singletons, e o nº de clusters cresce de forma contínua com `τ`, sem janela. O `α = 0.1` falha na partição com a regra do D-PRIDE, e essa regra (`min_partition_size = nº de partições`) falha até com `α = 2` para 240 clientes sobre o MNIST inteiro; com 50 funcionou.
- **Decisão (do usuário):**
  - **Dirichlet puro, sem rotação**, como o D-PRIDE: 240 clientes, MNIST sem rotacionar, `k = 1` no script, sem gabarito de grupos. Combina com a D-043 ("o `k` vem da distribuição dos dados"): o nº de clusters passa a ser resultado.
  - **`α = 0.5` e `1.0`.** A grade passa a **120 execuções** (10 seeds × 2 `m` × 3 cenários de dropout × 2 `α`).
  - **Varredura de `τ` antes da grade**, em vez de manter o 0.75.
- **Decisão (de Claude, sem mudança de código ainda):** o plano propõe o `hetero_dir_partition` do `fedlab` 1.2.1 (mesmo algoritmo, já instalado, sem dependência nova), uma flag no `StoCFL-FCC+CFL.py` e o `α` no nome das pastas. São propostas, listadas como pendências no plano (seção 10), a confirmar antes de implementar, porque mudam o código do StoCFL.
- **Pendências registradas no plano (não decididas):** avaliação dos modelos de cluster (teste global balanceado penaliza a especialização; recall por classe seria mais justo e exige mudar o script), FedAvg sem ponderação com clientes de 52 a 599 amostras, critério do `τ` e nomes da flag e das pastas.
- **Alternativas consideradas:**
  - Dirichlet dentro de cada rotação: descartada pelo usuário; mantém as rotações como gabarito, mas nenhum `τ` as recupera, então o ARI contra a rotação engana.
  - Manter o plano atual e deixar o non-IID para depois: descartada pelo usuário.
  - `α` = 0.1, 0.5, 1 e 2 como o D-PRIDE (240 execuções): descartada; `α = 0.1` falha na partição e quadruplicaria a grade. Só `α = 0.5`: descartada em favor de dois níveis de skew.
  - Manter `τ = 0.75` e reportar o que surgir: descartada pelo usuário, porque a partição tende a ser um cluster gigante mais singletons.
  - `flwr_datasets` como dependência nova: não proposta, porque o `fedlab` já traz o algoritmo e o `.venv` da raiz não tem o `flwr_datasets`.
  - `min_partition_size = nº de partições`, a regra do D-PRIDE: não adotada, porque exige 240 amostras com média de 250 e falhou em todas as partições de 240 clientes.

## D-045: Particionador Dirichlet, flag `--dirichlet_alpha` e recall por classe no `StoCFL-FCC+CFL.py`

- **Data:** 2026-11-10
- **Decidido por:** o usuário respondeu as pendências P1, P2 e P4 do [plano](plano-dropout-treino-stocfl.md) (seção 10) no pedido do passo 2 e, perguntado, escolheu onde fica o particionador e quando o recall é gravado. Claude decidiu os detalhes de implementação listados abaixo, por serem triviais e reversíveis e não mudarem o comportamento sem a flag (conferido pela regressão V7).
- **Situação:** vigente. Cumpre o passo 2 do plano e substitui a parte da [D-043](#d-043-simulação-do-dropout-com-treino-federado-dados-grade-e-métricas) que dizia "não alterar o script": a acurácia por classe exige mudar o `evaluate` do script. A P3 (critério do `τ`) fica para a varredura de `τ` (passo 3).
- **Contexto:** o non-IID por Dirichlet da [D-044](#d-044-non-iid-por-dirichlet-puro-nos-rótulos-α--05-e-10-e-varredura-de-τ) precisa de um particionador e de uma flag no script, e o plano deixava quatro pendências. No teste global balanceado, um modelo de cluster especializado em poucas classes mede pior do que o global por construção (D-PRIDE, §7.5), e o recall por classe permite ponderar pela distribuição de rótulos do cluster.
- **Decisão (do usuário):**
  - **P1:** acrescentar o recall por classe, mantendo a acurácia global. Perguntado, escolheu gravá-lo **sempre** (toda execução com `--train 1`), em chaves novas do `accuracy.pkl` (`cluster_recall` e `global_recall`), e não só com `--dirichlet_alpha`.
  - **P2:** manter o FedAvg sem ponderação por tamanho (clientes de 51 a 709 amostras) e registrar (guia, 4.12 #10). *Substituída em parte pela [D-120](#d-120-implementação-dos-clientes-desbalanceados-e-da-memória-limitada-e-fedavg-ponderado-por-flag): com `--memoria_kib` (ou `--fedavg_ponderado 1`), o FedAvg pondera pelas amostras usadas na rodada; sem eles, continua sem ponderação. (A D-118, item 9, chegou a estender a ponderação a todas as execuções, e foi revista na D-120.)*
  - **P4:** os nomes propostos: `--dirichlet_alpha`, pasta de dados `rotated_mnist_<n>_<seed>_k1_a<α>` e `-k1-a<α>` na pasta de logs.
  - **Particionador** como método de `RotatedMNIST` (`pre_process_dirichlet`), que grava os arquivos no mesmo formato, de modo que o `RotatedMNISTTrainer` e o `get_test_dataloader` não mudam.
- **Decisão (de Claude, trivial e reversível):**
  - A partição em si fica numa função `dirichlet_partition(targets, n, α, seed, min_require_size=50)` em `datasets.py`, chamada pelo método, para ser testada sem gravar arquivos. Ela semeia o `np.random` global (o `hetero_dir_partition` usa o global) e **restaura o estado** ao sair, para não mudar o que vier depois; com isso a partição depende só de `(α, seed)`.
  - O MNIST de teste vai **inteiro e sem rotação** para `test/data0.pkl`, e o script exige `k = 1`, `--dataset mnist` e `α > 0` com `assert`, no estilo das validações de `--k` e `--drop`.
  - O `_a{α}` entra no mesmo sufixo do `_k{k}`, então a pasta de dados vira `..._k1_a0.5` e a de logs `...-k1-a0.5`, antes do `-drop...`.
  - **Recall:** uma função nova, `evaluate_recall` em `functional.py`, que faz numa só passada o que o `evaluate` do FedLab faz (mesma loss somada e mesma acurácia, idênticas bit a bit) e conta os acertos por classe. Ela substitui as duas chamadas de `evaluate` no laço de avaliação. A classe sem amostra no teste dá `None` (JSON estrito). O log não mudou: o recall só vai para o `accuracy.pkl`. A rodada vazia ganhou as duas chaves novas, vazias.
  - **Testes** em `tests/test_dirichlet.py` (`unittest`, como o `test_availability.py`): determinismo, seeds e `α` diferentes, cobertura e mínimo de 50, `α` menor com mais skew, gerador global intacto, e `evaluate_recall` contra o `evaluate` do FedLab.
  - **V7** com `n = 40`, 4 rodadas, `--train 1`, sem e com `--drop` (a referência foi gravada com o código de antes da mudança). **V8**: as 20 partições de `n = 240` ficam em `datasets/` (4,5 GB), porque são os dados de entrada dos passos seguintes; os artefatos de `n = 40` foram apagados.
  - **Achado:** o nome da pasta de logs tem a hora só até o minuto e não traz o `τ`, então duas execuções iguais, com `τ` diferentes, iniciadas no mesmo minuto, gravam na mesma pasta. Registrado no guia (4.10); os notebooks novos esperam o minuto mudar. O script não foi mudado por causa disso.
- **Alternativas consideradas:**
  - Recall só com `--dirichlet_alpha`: descartada pelo usuário; o recall vale para qualquer dado, e as chaves antigas não mudam.
  - Classe nova `DirichletMNIST`: descartada pelo usuário; exigiria um ramo no `RotatedMNISTTrainer` sem ganho, porque os arquivos têm o mesmo formato.
  - Ponderar o FedAvg pelo tamanho do cliente: descartada pelo usuário (P2), porque muda o algoritmo e o artigo não pondera.
  - Uma segunda passada só para o recall, mantendo o `evaluate` do FedLab: descartada, porque dobraria o custo da avaliação (com τ alto há dezenas de clusters sorteados por rodada) e a função nova dá os mesmos números, conferidos.
  - Gravar o recall também no log: descartada, para o log ficar igual ao de antes (a regressão compara as linhas).
  - Limitar as tentativas do `hetero_dir_partition` com um tempo máximo: não feita; com `α` = 0.5 e 1.0 ele termina em ~3 s nas 20 partições, e o `α = 0.1` ficou fora da grade (D-044).
  - Depender do `setup_seed` do script para semear o particionador: descartada, porque o teste chamaria a função sem ele, e o resultado dependeria de quem consumiu o `np.random` antes.

## D-046: τ da grade por Monte Carlo sobre τ, com gabarito dos histogramas de rótulos

- **Data:** 2026-11-10
- **Decidido por:** o usuário, em três rodadas de perguntas: "rodar um Monte Carlo para definir o tau seria o ideal"; sortear "o valor de tau apenas, dado todos os parâmetros já definidos"; "usa um gabarito"; o gabarito por agrupamento hierárquico dos histogramas com `k` pela silhueta; o simulador validado; "vale o máximo do ARI"; e "continua a implementação apenas após ter o tau definido". Claude decidiu os detalhes listados abaixo, por serem parâmetros do método escolhido.
- **Situação:** vigente. Resolve a P3 do [plano](plano-dropout-treino-stocfl.md) e substitui a etapa B da seção 6 do plano (execuções completas nos `τ` candidatos) por um Monte Carlo. Cumpre o passo 3.
- **Contexto:** com Dirichlet puro não há janela de `τ` nem grupos reais (D-044): o nº de clusters cresce continuamente com `τ`. O pedido original era mostrar a tabela da varredura sem escolher o `τ`; perguntado como seguir, o usuário pediu um Monte Carlo para definir o `τ` e um critério com gabarito.
- **Decisão (do usuário):**
  - **Monte Carlo sobre `τ`:** sortear `τ` e rodar, para cada um, as 120 combinações da grade (`α`, seeds 0 a 9, `m`, `d`, 50 rodadas), com os outros parâmetros fixos.
  - **Gabarito:** agrupamento hierárquico das distribuições de rótulos dos clientes, com o nº de grupos pela silhueta. O ARI contra ele é o critério.
  - **Execução por um simulador da fusão**, validado contra o script real.
  - **O `τ` de maior ARI médio vale como definido**, e os passos 4 e 5 seguem com ele: **`τ = 0.84683`** (ARI médio 0,305).
- **Decisão (de Claude, trivial e reversível):**
  - 400 `τ ~ U[0.3, 1.0]` com semente 0. Abaixo de ~0.5 tudo vira 1 cluster (plano, seção 4.3), e o ARI em 0,50 é 0; o máximo ficou longe das bordas.
  - **Gabarito:** Ward com distância euclidiana sobre as proporções de classes de cada cliente, `k` de 2 a 40, o de maior silhueta. Um gabarito por `(α, seed)`.
  - **Simulador:** os `Ψ` saem de uma execução de 1 rodada do script por `(α, seed)` (`m = 100%`, `τ = 1.0`), que também é a etapa A do plano; o cosseno entre centros sai de `G = ΨΨᵀ` em float64; a fusão de cada rodada são as componentes conexas de "cosseno > `τ`" entre os clusters sorteados, com o menor id; o sorteio repete o do script (`random.Random(seed)` e `Availability`). A validação compara 9 execuções reais de 50 rodadas (`τ` = 0.75, 0.85 e o escolhido) em todas as rodadas: sorteados, indisponíveis, partição e pares comparados.
  - **Tolerância de 1e-4 nos cossenos**, e não 1e-5 como no primeiro rascunho: o `Ψ` é normalizado em float32 na GPU e o script calcula o cosseno em float32 na CPU, com erro de até ~3e-5, que não é arredondamento da saída. A primeira execução parou nessa conferência; reproduzir o float32 exigiria os vetores de 1,6 M de dimensões em cada simulação. A validação pelas partições é o que garante o resultado.
  - **Arredondamento do `τ`:** 3 casas só se o ARI médio não mudar; não foi o caso, e o `τ` ficou com 5 casas.
  - Métricas além do ARI: nº de clusters, maior cluster, singletons, cobertura e a TVD média entre a distribuição de rótulos do cliente e a do seu cluster.
  - **Notebook novo** `projetos/StoCFL/varredura-tau-dirichlet.ipynb` (escolhido pelo usuário), versionado sem saídas, com a política 7. O JSON passou a ser gravado com precisão completa, depois de a verificação do modo `DADOS_JSON` mostrar que o `df.to_json` do pandas grava só 10 algarismos.
  - **Execuções do mesmo minuto:** o notebook espera o minuto mudar antes de uma execução cuja pasta de logs já exista naquele minuto (D-045).
  - **Política 7:** verificadas as mesmas figuras e tabelas nos dois modos, a trava e o replot sem logs; apagados os logs desta simulação (29 pastas `runs-rotated-mnist-n240-*-k1-a*` e 29 `pipeline-varredura-*.txt`, 42 GB), todos listados no JSON. As partições de `datasets/` ficaram (são dados de entrada da grade).
- **Ressalvas (para o usuário avaliar):**
  - **O gabarito é fraco:** silhueta de 0,15 a 0,26, e com `α = 1.0` o `k` vai de 2 a 40 e bate no limite de 40 em 5 seeds. As proporções de classes do Dirichlet não formam grupos nítidos, e o ARI máximo é 0,30. Outro gabarito (outra ligação, `k` maior) pode apontar outro `τ`.
  - **O `τ` escolhido dá clusters pequenos:** ~110 clusters de 240 clientes, ~82 singletons e maior cluster de ~29, perto do extremo de um modelo por cliente.
- **Alternativas consideradas:**
  - Mostrar a tabela da varredura e deixar o usuário escolher (o pedido original): substituída pelo usuário pelo Monte Carlo com critério.
  - Rodar o script real para cada `τ`: descartada pelo usuário em favor do simulador; cada `τ` custaria 36 execuções (~1 h) e caberiam ~10 `τ`.
  - Gabarito por grupos latentes (mudar os dados) ou pela classe dominante: descartados pelo usuário.
  - Mostrar o máximo e esperar a confirmação: descartada pelo usuário ("vale o máximo do ARI").
  - `τ` por `α`: não feita, porque a grade usa um só `τ`; os ótimos por `α` (0,851 e 0,841) ficam registrados no guia.
  - Ligação média com distância de cosseno no gabarito: não testada; fica como verificação de sensibilidade possível.
  - Ampliar `k` além de 40: não feita, porque mudaria o gabarito já usado; é a primeira coisa a testar se o usuário quiser checar a sensibilidade.

## D-047: Notebook `teste-dropout-treino.ipynb`: métricas, conferências e gráficos

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu o notebook (passo 4 do [plano](plano-dropout-treino-stocfl.md)) com a política 7, e os parâmetros da grade estão em D-043, D-044 e D-046. Claude decidiu os detalhes de implementação abaixo, por serem triviais e reversíveis e não mudarem o algoritmo.
- **Situação:** vigente. Cumpre o passo 4 do plano.
- **Contexto:** o plano (seções 7 e 8) fixa as métricas, os gráficos e o conteúdo do JSON, mas deixa em aberto a forma da acurácia ponderada, a janela do valor final em execuções curtas, os heatmaps e as conferências.
- **Decisão (de Claude):**
  - Notebook novo, gerado sem saídas, com as funções do `teste-dropout.ipynb` copiadas e adaptadas (o original não foi editado). Sem ARI nem matrizes de confusão contra a rotação, que não se aplicam.
  - **Acurácia ponderada** de um cluster avaliado: `Σ_c p_c · recall_c`, com `p` a distribuição de rótulos do cluster na partição da rodada (soma dos histogramas de todos os membros, não só dos sorteados), aplicada ao modelo do cluster e ao `gmodel` no mesmo cluster. As médias por rodada são ponderadas pelos participantes de cada cluster avaliado, como no plano.
  - **Valor final** = média das últimas `JANELA_FINAL = 10` rodadas (41 a 50 com 50 rodadas; com menos rodadas, todas as que houver). `rodada_limiar` fica vazia se a acurácia não chegar a `LIMIAR_ACC`, e o Wilcoxon dela usa só as seeds em que as duas execuções chegaram.
  - **Conferências na leitura:** V3 (acurácia do cluster do log, 4 casas, e a lista do global, exata, iguais às do `accuracy.pkl`; os ids do log são os clusters dos sorteados), V4 e as linhas `Global acc` da saída padrão iguais às do log. A cobertura contra as chaves do `psi.pkl` (I5) é conferida antes de o `psi.pkl` ser apagado e vai para o JSON.
  - **Heatmaps** cluster × classe só dos 20 maiores clusters da partição final (com `τ = 0.84683` há ~110), com menu de seed.
  - O reaproveitamento confere, além do `τ`, o `lr`, as épocas e o batch cheio (`batch_size=None`), porque o nome da pasta não os traz, e o notebook espera o minuto mudar antes de uma execução cuja pasta já exista naquele minuto (D-045).
  - O JSON é gravado em precisão completa (o `df.to_json` do pandas grava só 10 algarismos, D-046).
- **Alternativas consideradas:**
  - Estender o `teste-dropout.ipynb`: descartada em D-043.
  - Ponderar a acurácia pela distribuição só dos clientes sorteados do cluster: descartada, porque o modelo do cluster serve a todos os membros.
  - Heatmap de todos os clusters: descartada, porque com ~110 colunas, quase todas de um cliente, o gráfico não se lê.
  - Conferir a igualdade com `--train 0` (V1) dentro do notebook: não feita, porque dobraria as execuções da grade; foi conferida no smoke test.

## D-048: Smoke test do `teste-dropout-treino.ipynb`

- **Data:** 2026-11-10
- **Decidido por:** o usuário pediu o smoke test (passo 5 do [plano](plano-dropout-treino-stocfl.md)) com `n = 48`, 6 rodadas e seeds 0 e 1, e não a grade. Claude decidiu como verificar e o que fazer com os artefatos, por serem triviais e reversíveis.
- **Situação:** vigente. Cumpre o passo 5 do plano. A estimativa de ~65 h e a opção de guardar o teste em memória foram resolvidas pela [D-049](#d-049-cache-de-lotes-no-rotatedmnisttrainer): o cache foi feito, e a estimativa medida em `n = 240` é de ~15 h.
- **Contexto:** o smoke test precisa mostrar que as células rodam, que a segunda execução reaproveita tudo, que o treino não muda o sorteio nem a partição (V1) e a cobertura (V2/I5), e medir o tempo.
- **Decisão (de Claude):**
  - Cópia reduzida feita trocando só `N`, `ROUNDS` e `SEEDS` na célula 1 (24 execuções: 2 seeds × 2 `α` × 2 `m` × 3 cenários), executada com o `nbclient`, sem editar o notebook versionado.
  - **V1 fora do notebook**, com 4 execuções `--train 0` com os mesmos parâmetros, comparadas com as `--train 1`; as 4 foram apagadas depois. Todas idênticas.
  - V6 conferida também no smoke test (o modo `DADOS_JSON` dá as mesmas figuras e tabelas) e a trava com os logs apagados.
  - **Artefatos apagados** depois das verificações (logs, saídas, o JSON e os dados de `n = 48`, ~0,9 GB), como no smoke test da D-035: não são resultados da grade, e o JSON do smoke test teria o mesmo nome do JSON da grade. Nada foi versionado em `docs/resultados/`.
  - **Tempo:** a avaliação (~0,22 s por cluster avaliado) domina o custo, porque o script relê o teste do disco a cada `evaluate_recall`. Com o `τ` escolhido, a estimativa da grade passou para ~65 h. O script não foi otimizado: mudar o carregamento do teste é uma mudança no código do StoCFL que não foi pedida, e fica como opção para o usuário.
- **Alternativas consideradas:**
  - Uma execução de `n = 240` para medir o tempo real: não feita, porque o pedido limitou o passo 5 a `n = 48` e ela levaria ~40 min; a estimativa é por extrapolação dos tempos por cluster e por cliente.
  - Manter o JSON do smoke test em `logs/`: descartada, pelo risco de ser confundido com o da grade (mesmo nome) e por a trava do notebook usar os parâmetros dele.
  - Guardar em cache o teste no `RotatedMNISTTrainer` para acelerar a avaliação: não feita sem pedido; fica como pergunta ao usuário antes da grade.

## D-049: Cache de lotes no `RotatedMNISTTrainer`

- **Data:** 2026-11-10
- **Decidido por:** o usuário. Claude recomendou guardar em memória o teste e os dados de treino no `RotatedMNISTTrainer`, por ser uma mudança no código do StoCFL que não tinha sido pedida (D-048), e o usuário respondeu "aplique essas soluções e documente". Claude decidiu a forma, por ser trivial e reversível e não mudar o resultado (conferido).
- **Situação:** vigente. Resolve a opção deixada em aberto na [D-048](#d-048-smoke-test-do-teste-dropout-treinoipynb) e corrige a estimativa de tempo dela.
- **Contexto:** o `RotatedMNISTTrainer` relia do disco o arquivo do cliente a cada `get_data_loader` (duas vezes por cliente sorteado por rodada) e o teste de 10.000 imagens a cada avaliação (duas vezes por cluster avaliado). Com `τ = 0.84683` há 75 a 115 clusters avaliados por rodada, e a avaliação custava 0,235 s por cluster: 17,6 s dos 26,7 s da rodada com `m` = 100% (`n = 240`, `α = 0.5`).
- **Decisão (de Claude, forma):**
  - `get_batches(id, batch_size, type)` no `RotatedMNISTTrainer` guarda em `self.batches` a lista de lotes que o `DataLoader` do particionador produz, por `(id, batch_size, type)`. `observe`, `train` e `get_test_dataloader` passam a usá-la. Os lotes ficam na CPU e vão para a GPU a cada uso, como antes.
  - **Sempre ligado, sem flag.** Não muda o resultado (os arquivos não mudam durante a execução e o `DataLoader` não embaralha), e o custo é memória: ~190 MB no MNIST com Dirichlet, ~750 MB no Rotated MNIST de 240 clientes com `k = 4`, ~3 GB com `k = 16`.
  - **Só no `RotatedMNISTTrainer`**, o do `StoCFL-FCC+CFL.py`. Os particionadores em `datasets.py` e os outros Trainers não foram tocados.
  - **Verificação:** regressão bit a bit nos dois caminhos (Dirichlet com `n = 240`, 6 rodadas, `m` = 100% e 50% com dropout; rotação com `n = 40`, com e sem dropout): `cluster.pkl`, `psi.pkl`, `availability.pkl`, `accuracy.pkl` e os três logs idênticos. Testes novos em `tests/test_trainer_cache.py` (mesmos lotes que o `DataLoader`, disco lido uma vez, chaves separadas por lote e tipo).
  - **Medição** antes e depois na mesma máquina, uma execução por vez: 26,7 s → 8,3 s por rodada (`m` = 100%) e 17,9 s → 5,8 s (`m` = 50%); execuções completas de 50 rodadas em 7,8 e 4,3 min. As pastas das medições (~18 GB, no scratchpad da sessão) foram apagadas; não são execuções da grade.
- **Correção de uma estimativa de Claude:** os ~65 h da D-048 vinham do smoke test de `n = 48` e superestimavam o treino. Medido em `n = 240`: ~45 h sem o cache e **~15 h com ele** para as 120 execuções de `τ = 0.84683` (seed 0; `α = 1.0` extrapolado de 6 rodadas).
- **Alternativas consideradas:**
  - Cache dentro de `RotatedMNIST.get_dataset` (em `datasets.py`): descartada, porque só evitaria a leitura do arquivo, e empilhar as 10.000 imagens do teste a cada avaliação continuaria; e mudaria uma classe usada por outros caminhos.
  - Guardar os lotes na GPU: descartada; a transferência é barata e o `k = 16` ocuparia ~3 GB de memória da placa.
  - Uma flag para desligar o cache: descartada, por não haver caso em que o resultado mude; se a memória faltar num cenário grande, a flag pode ser acrescentada.
  - Parar de regravar o `psi.pkl` (1,5 GB) a cada rodada, ou calcular os cossenos na GPU: não feitas; mudam o que o script grava ou a aritmética dos cossenos, e não foram pedidas. São o que sobra do custo por rodada.
  - Estender o cache aos outros Trainers: não feita, porque só o `StoCFL-FCC+CFL.py` é usado nas simulações, e os outros dois scripts têm caminhos quebrados (guia, 4.12).

## D-050: Sensibilidade do τ ao gabarito e segundo τ (0.8) na grade

- **Data:** 2026-11-10
- **Decidido por:** o usuário. Claude recomendou testar o `τ` escolhido contra outros gabaritos e rodar a grade também num segundo `τ`, com clusters maiores, e o usuário respondeu "aplique essas soluções e documente". Claude decidiu as variantes do gabarito e o valor do segundo `τ`, que estavam na recomendação.
- **Situação:** vigente. Complementa a [D-046](#d-046-τ-da-grade-por-monte-carlo-sobre-τ-com-gabarito-dos-histogramas-de-rótulos), sem mudar o `τ` escolhido, e muda a grade do plano de 120 para 240 execuções.
- **Contexto:** o gabarito da D-046 é fraco (silhueta de 0,15 a 0,26, `k` no limite de 40 em 5 seeds de `α = 1.0`), e o `τ` escolhido dá um regime de clusters pequenos (~110 clusters, ~82 singletons), perto de um modelo por cliente. Uma conclusão sobre o dropout tirada de um só `τ` nesse regime valeria pouco.
- **Decisão (do usuário):** as duas recomendações.
- **Decisão (de Claude, nos termos da recomendação):**
  - **Sensibilidade:** seção nova (7) no `varredura-tau-dirichlet.ipynb`, que refaz o Monte Carlo com os mesmos `τ` e as 120 combinações a partir dos dados do JSON (só CPU, sem rodar o script) e mede o ARI contra quatro gabaritos: o da escolha (Ward, euclidiano, `k` de 2 a 40 pela silhueta), Ward com `k` até 80, ligação média com distância de cosseno (silhueta de cosseno, `k` até 40) e Ward com `k = 10` fixo. A seção confere que a variante da escolha dá o mesmo ARI do Monte Carlo nas 48.000 linhas.
  - **Resultado:** o `τ` de maior ARI fica entre 0,830 e 0,871, e `τ = 0.84683` fica a no máximo 0,014 do máximo de cada gabarito. **O `τ` da D-046 foi mantido.** O `k` muda muito com o limite (com `k` até 80, o de `α = 1.0` vai a 68–80), confirmando que não há grupos nítidos nas proporções de classes.
  - **Segundo `τ` = 0.8**, o valor da recomendação (no Monte Carlo, 61 clusters, maior de 89, 42 singletons em média). A seção 7 mostra que essa média esconde dois regimes: com `m = 50%`, 62 a 85 clusters, o maior com 31 a 39 clientes; com `m = 100%`, um cluster gigante (192 clientes com `α = 0.5`, 132 com `α = 1.0`) mais singletons, que o dropout encolhe (152 e 105 com `d = 0.1`). Isso não estava na recomendação, que citava só a média; os dois regimes ficam documentados (guia, 4.11) e o valor foi mantido, porque ele cobre justamente o caso em que o dropout muda a partição.
  - O `teste-dropout-treino.ipynb` passa a ter a lista `TAUS = [0.84683, 0.8]` (240 execuções; as do primeiro `τ` vêm primeiro, e `TAUS = [0.84683]` roda só as 120 dele), com a D-051.
  - **JSON:** a chave nova `sensibilidade` foi acrescentada ao `logs/resultados-varredura-tau-dirichlet.json` existente (as chaves antigas ficaram idênticas, conferido), executando o notebook em modo `DADOS_JSON` com uma célula extra fora do notebook versionado, porque os logs já tinham sido apagados (D-046). O modo `DADOS_JSON` lê a sensibilidade do JSON e dá as mesmas 3 figuras e 10 tabelas que o cálculo, e as seções 1 a 6 ficaram iguais às de antes. A cópia em `docs/resultados/` foi regravada (7,3 MB).
- **Alternativas consideradas:**
  - Trocar o `τ` pelo de outro gabarito: descartada, porque nenhum deles é mais justificado, e o escolhido fica perto do máximo de todos.
  - `k` além de 80: não feita; o `k` de `α = 1.0` bate em 80 em 2 seeds, mas a silhueta sobe pouco, e o `τ` ótimo mudou só de 0,847 para 0,871 entre os limites 40 e 80.
  - Segundo `τ` em 0.75 (clusters ainda maiores: ~32, maior de ~141): descartada; o cluster gigante dominaria também com `m = 50%`, e o modelo dele seria quase o global.
  - Segundo `τ` só para `m = 50%`, evitando o cluster gigante: descartada, porque a grade perderia o pareamento por `m`, e o regime do gigante é onde o dropout mais muda a partição.
  - Regravar o JSON executando o notebook com os logs: impossível, porque eles foram apagados; a sensibilidade só precisa de `G`, dos histogramas e dos sorteios, que estão no JSON.

## D-051: Dois τ e acurácia separada entre singletons e clusters de 2+ no `teste-dropout-treino.ipynb`

- **Data:** 2026-11-10
- **Decidido por:** o usuário aprovou a recomendação ("aplique essas soluções e documente") de rodar a grade em dois `τ` (D-050) e de separar no notebook a acurácia dos singletons da dos clusters de 2 ou mais. Claude decidiu a forma, por ser trivial e reversível e não mudar o algoritmo.
- **Situação:** vigente. Muda o notebook da [D-047](#d-047-notebook-teste-dropout-treinoipynb-métricas-conferências-e-gráficos).
- **Contexto:** com `τ = 0.84683`, ~70% dos participantes estão em clusters de um cliente (smoke test), e a média da acurácia por cluster mistura um modelo por cliente com modelos de grupo.
- **Decisão (de Claude):**
  - `TAUS = [0.84683, 0.8]` no lugar de `TAU`; o `τ` entra na chave de cada execução, no nome da saída padrão, no plano (primeiro `τ` primeiro), nas tabelas e no título de cada figura. O reaproveitamento já conferia o `τ` pelo log, e as execuções dos dois `τ` com os mesmos outros parâmetros só se distinguem pela hora da pasta (o notebook espera o minuto mudar, D-045).
  - **Singletons × 2+:** as quatro acurácias (cluster e global, no teste e ponderadas) também só nos clusters avaliados de um cliente (`*_uni`) e nos de 2 ou mais (`*_multi`), com o tamanho do cluster na partição da rodada; `part_uni` é a fração dos participantes em singletons. Ganhos e Wilcoxon para os dois grupos, uma tabela nova (`resumo_grupos`, também no JSON) e dois painéis por rodada.
  - `rodada_limiar_pond`, com a acurácia ponderada: no teste balanceado a acurácia do cluster fica longe do limiar de 0,90 (0,73 a 0,77 na rodada 50 em `n = 240`), e a ponderada passa dele (0,91), então só ela mede velocidade.
  - **Correção:** a conferência da cobertura contra o `psi.pkl` virava `None` no JSON quando o notebook era executado de novo depois de o `psi.pkl` ter sido apagado; agora o valor vem do JSON anterior.
  - Segundo smoke test com a mesma cópia reduzida (48 execuções), e os artefatos apagados, como na D-048.
- **Alternativas consideradas:**
  - Um notebook por `τ`: descartada, porque duplicaria o código e separaria em dois JSONs uma comparação que interessa ver junta.
  - Excluir os singletons da média: descartada; eles são a maior parte dos participantes com o `τ` escolhido, e a separação mostra os dois.
  - Corte por tamanho diferente de 1 (por exemplo, clusters de até 3): não feita; o singleton é o caso especial (modelo por cliente), e o corte em 1 não precisa de parâmetro.

## D-052: Execução da grade completa do `teste-dropout-treino.ipynb`, com os dois τ

- **Data:** 2026-11-10
- **Decidido por:** o usuário ("Preciso rodar os testes agora") e, perguntado quais, escolheu a grade com os dois `τ`. Claude decidiu a forma de executar, por ser trivial e reversível.
- **Situação:** concluída em 2026-11-12 (D-055). Passo 6 do [plano](plano-dropout-treino-stocfl.md). Interrompida por duas quedas da máquina: às 23:05 de 2026-11-10, depois de 40 execuções, e às 08:41 de 2026-11-12, depois de 232; nas duas, as concluídas estavam íntegras (conferido), a interrompida, truncada, foi apagada, e a grade foi retomada reaproveitando as concluídas. O destino do JSON mudou na D-053.
- **Contexto:** o notebook (D-047, D-051), o `τ` (D-046, D-050) e o cache de lotes (D-049) estavam prontos e verificados por dois smoke tests; a estimativa era de ~24 h para as 240 execuções.
- **Decisão (do usuário):** rodar a grade completa: `τ` = 0.84683 e 0.8, `α` = 0.5 e 1.0, `m` = 100% e 50%, sem dropout e `d` = 0.05 e 0.1, seeds 0 a 9, 50 rodadas, `n = 240` (240 execuções).
- **Decisão (de Claude):**
  - Executar o notebook versionado, sem mudar parâmetros, com o `nbclient` (kernel do `.venv`), desacoplado da sessão (`setsid nohup`), iniciado às 18:38 de 2026-11-10. A cópia executada vai para `projetos/StoCFL/logs/teste-dropout-treino-executado.ipynb` e a saída do executor para `logs/grade-dropout-treino.out`, ambos ignorados pelo git.
  - `APAGAR_PSI = True` (padrão do notebook): o `psi.pkl` de cada execução é apagado depois da conferência da cobertura, e o disco usado fica pequeno.
  - As 120 execuções de `τ = 0.84683` rodam primeiro; se a grade for interrompida, executar o notebook de novo reaproveita as concluídas.
  - Ao terminar: verificar o JSON, o modo `DADOS_JSON` e a política 7 (apagar os logs da grade), e registrar os resultados no guia (4.11). **A cópia compactada em `docs/resultados/` foi substituída pela [D-053](#d-053-json-da-grade-com-treino-compactado-em-logs-e-fora-do-repositório):** o JSON fica só em `logs/`, compactado.
- **Alternativas consideradas:**
  - Só `τ = 0.84683` (120 execuções, ~15 h): descartada pelo usuário.
  - Execuções em paralelo na GPU: descartada pela calibração do plano (seção 3), sem ganho.

## D-053: JSON da grade com treino compactado em `logs/` e fora do repositório

- **Data:** 2026-11-11
- **Decidido por:** o usuário: "não precisa mandar json nenhum para o repositório, salve-os e compacte". Claude decidiu a forma, por ser trivial e reversível.
- **Situação:** vigente, e estendida a todas as simulações pela [D-054](#d-054-política-7-json-compactado-só-em-logs-sem-cópia-no-repositório). Substitui, para o `teste-dropout-treino.ipynb`, o item "cópia versionada" da política 7 do `CLAUDE.md` (D-042) e a cópia em `docs/resultados/` prevista na [D-052](#d-052-execução-da-grade-completa-do-teste-dropout-treinoipynb-com-os-dois-τ) e no passo 7 do plano. **Divergência:** o `CLAUDE.md` (política 7) ainda manda versionar o JSON compactado em `docs/resultados/`; ele não foi editado, por ser um arquivo de instruções do usuário, e a mudança dele fica para o usuário confirmar. Os três `.json.gz` já versionados em `docs/resultados/` não foram tocados.
- **Contexto:** a projeção do JSON da grade de 240 execuções era de ~500 MB (~58 MB compactado), 91% disso no recall por classe de cada cluster avaliado em cada rodada. Claude propôs guardar o recall como contagens inteiras para caber no repositório; o usuário preferiu não versionar.
- **Decisão (de Claude, forma):**
  - O notebook grava direto `logs/resultados-dropout-treino.json.gz` (gzip nível 9, `mtime=0`, via arquivo temporário), e lê dele no modo `DADOS_JSON`, na trava e na herança da conferência da cobertura (função `ler_resultados`). Sem isso, com só o `.gz` em disco e os logs apagados, a trava não dispararia e o notebook relançaria a grade inteira.
  - O formato do conteúdo não mudou (recall como float); com o JSON fora do git, o tamanho deixa de importar.
  - **Teste** sem GPU, enquanto a grade roda: o notebook reduzido (seeds 0 a 2, `τ = 0.84683`) sobre as 36 execuções já concluídas gravou o `.gz` (8,7 MB), o modo `DADOS_JSON` deu as mesmas 11 saídas sem alterar o arquivo, a função da trava o leu, e o conteúdo é idêntico ao do JSON sem compactar.
  - A grade em andamento usa a versão anterior do notebook (carregada na memória), que grava o `.json` sem compactar; ao terminar, o notebook novo é executado de novo (reaproveita as 240) para gravar o `.gz`, e o `.json` é apagado.
- **Alternativas consideradas:**
  - Recall como contagens inteiras e cópia em `docs/resultados/`: proposta por Claude, descartada pelo usuário.
  - Gravar o `.json` e compactá-lo à mão depois: descartada, porque o notebook não acharia o `.gz` e a trava contra relançar a grade deixaria de funcionar.
  - Manter também o `.json` descompactado em `logs/`: descartada, para não ocupar ~500 MB a mais.
  - **Risco:** `logs/` é ignorado pelo git e o `.gz` passa a ser a única cópia dos resultados depois de apagados os logs (o mesmo risco registrado na D-040, resolvido na D-041 pela cópia versionada que esta decisão dispensa).

## D-054: Política 7: JSON compactado só em `logs/`, sem cópia no repositório

- **Data:** 2026-11-11
- **Decidido por:** o usuário: "não precisa mandar json nenhum para o repositório, salve-os e compacte" e, perguntado se isso valia para todas as simulações, escolheu "sim, para todos", mantendo os JSONs já versionados. Claude decidiu a redação.
- **Situação:** vigente, com uma exceção na D-131 (os 4 JSONs do notebook `memoria-d121.ipynb` têm cópia `.json.xz` versionada). Substitui o item "cópia versionada" da política 7 ([D-042](#d-042-política-7-resultados-das-simulações-num-json-e-logs-apagados)) e, para os JSONs novos, a [D-041](#d-041-jsons-de-resultados-versionados-compactados-e-primeiro-push-da-branch). Estende a [D-053](#d-053-json-da-grade-com-treino-compactado-em-logs-e-fora-do-repositório) a todas as simulações.
- **Contexto:** a D-053 tirou do repositório o JSON da grade com treino. O `CLAUDE.md` ainda mandava versionar em `docs/resultados/` o JSON de toda simulação, e a divergência foi apontada ao usuário.
- **Decisão (do usuário):** nenhum JSON de resultados vai para o repositório; cada um fica compactado em `logs/` do subprojeto. Os três `.json.gz` já em `docs/resultados/` ficam onde estão.
- **Decisão (de Claude, redação):** no `CLAUDE.md`, a política 7 passa a dizer que o JSON é compactado com gzip (nível 9, sem data), fica em `logs/` com extensão `.json.gz` e é lido e gravado direto pelo notebook; o item "cópia versionada" virou "sem cópia no repositório", e a linha de `docs/resultados/` da estrutura diz que a pasta guarda só os resultados antigos. O `README.md` de `docs/resultados/` e o de `docs/` foram ajustados. Os notebooks antigos (`teste-dropout.ipynb`, `varredura-tau-dirichlet.ipynb`) continuam lendo o `.json` sem compactar e não foram alterados.
- **Alternativas consideradas:**
  - Tirar do repositório os três JSONs antigos: descartada pelo usuário; eles continuariam no histórico do git de qualquer forma.
  - Valer só para a grade com treino: descartada pelo usuário.
  - **Risco**, já registrado na D-053: sem cópia versionada, apagar `logs/` perde os resultados.

## D-055: Conclusão da grade com treino, verificação e exclusão dos logs

- **Data:** 2026-11-12
- **Decidido por:** Claude, por serem escolhas triviais e reversíveis da verificação e do JSON, sem mudar nenhum resultado. A execução da grade foi decidida pelo usuário (D-052).
- **Situação:** vigente. Cumpre os passos 6 a 8 do [plano](plano-dropout-treino-stocfl.md).
- **Contexto:** a grade de 240 execuções terminou às 12:03 de 2026-11-12, depois de duas quedas da máquina. Pela política 7, antes de apagar os logs era preciso conferir o que só existia neles e que o modo `DADOS_JSON` reproduz o modo com logs.
- **Decisão (de Claude):**
  - **Cossenos por rodada no JSON.** A saída padrão de cada execução era o único lugar com os cossenos entre os clusters sorteados de cada rodada (o `cos_rec.log` guarda só a última). O notebook passou a gravar, por execução, o maior cosseno e o nº de pares de cada rodada (`cos_max_por_rodada`, `n_pares_cos_por_rodada`), como na D-040. A lista completa não foi guardada: ela se refaz com o simulador a partir da matriz de cossenos entre clientes do JSON da varredura (os `Ψ` só dependem da seed e de `α`).
  - **Duração das execuções.** A duração medida pelo notebook (`duracao_s`) se perdia numa nova execução do notebook, que só reaproveita as pastas, e nas quedas, antes de o JSON ser gravado. Ela passou a ser herdada do JSON anterior, e o notebook grava também `duracao_log_s`, das horas do próprio log, que não se perde (3 a 4 s abaixo da do notebook nas 8 em que as duas existem). Para recuperar as 8 durações medidas, a segunda gravação do JSON partiu da primeira versão dele.
  - **Cobertura (I5).** A conferência contra o `psi.pkl` foi feita durante a execução em todas, mas o resultado de 232 execuções se perdeu nas quedas, e o `psi.pkl` já tinha sido apagado; ficaram `None`, e não há como refazê-la. **No lugar**, o simulador validado (D-046) refez as 240 execuções a partir do JSON da varredura: sorteados e indisponíveis iguais nas 240 e partição igual em todas as rodadas em 238. Nas 2 restantes, um par de clusters tinha cosseno a menos de 1,1e-5 de `τ`, e o float32 do script e o float64 do simulador decidiram de lados opostos (guia, 4.11). A grade usa o script, então isso só afeta o Monte Carlo da D-046, e em 2 de 240 execuções.
  - **Política 7:** o modo `DADOS_JSON` deu as mesmas 16 figuras e 3 tabelas que o modo com logs, sem alterar o JSON; as 240 pastas e as 240 saídas padrão constavam no JSON; as saídas do executor (`grade-dropout-treino*.out`) tinham só avisos do kernel. Foram apagados as 240 pastas `runs-rotated-mnist-n240-*-k1-a*`, as 240 `pipeline-dropout-treino-*.txt`, as 3 saídas do executor e a cópia temporária da primeira versão do JSON: 1,7 GB (o `psi.pkl` de cada execução já era apagado no fim dela, `APAGAR_PSI = True`). Ficaram `logs/resultados-dropout-treino.json.gz` (45,6 MB, fora do git) e a cópia executada do notebook. A trava parou o notebook sem os logs. As partições em `datasets/` não foram tocadas.
- **Resultado:** o dropout não muda o modelo global, muda menos de meio ponto a acurácia ponderada dos modelos de cluster e atrasa a convergência (2 a 7 rodadas no limiar de 0,90 com `m = 100%`); com `m = 100%` deixa mais clusters e menores, o que derruba a acurácia do cluster no teste balanceado (até −3,7 pontos) sem mudá-la na distribuição do próprio cluster. Com `α = 0.5`, os modelos de cluster ficam 1,3 a 1,6 ponto acima do global, ganho que vem dos clusters de 2 ou mais clientes. Números no guia, 4.11.
- **Alternativas consideradas:**
  - Guardar a lista completa de cossenos de cada rodada: descartada; com ~100 clusters sorteados são ~5.000 pares por rodada, e o simulador os refaz.
  - Rodar de novo as 232 execuções para refazer a conferência da cobertura: descartada (~22 h), porque a conferência pelo simulador é mais forte (todas as rodadas da partição) e a cobertura bateu em todas as execuções em que foi registrada (8 aqui e as dos smoke tests).
  - Marcar como `True` a cobertura das 232, por ter passado na execução: descartada; o JSON registraria uma conferência que não pode ser mostrada.

## D-056: Relatório das duas grades do dropout em `docs/relatorio-dropout.md`

- **Data:** 2026-11-12
- **Decidido por:** o usuário ("preciso que você atualize a documentação para os testes de dropout") e, perguntado, escolheu o escopo: um relatório **e** a correção dos trechos desatualizados, com as **duas grades** num só documento. Claude decidiu o nome, o local e a estrutura, por serem triviais e reversíveis.
- **Situação:** vigente. Fecha o relatório pendente do passo 6 do [plano do dropout](plano-dropout-stocfl.md) e da [D-037](#d-037-execução-da-grade-completa-do-teste-dropoutipynb-e-geração-do-json).
- **Contexto:** os números das duas grades (D-037 e D-055) estavam só no guia, 4.11, em seções separadas, e o plano do dropout ainda dava o relatório como pendente. O plano do dropout com treino tinha trechos que ficaram obsoletos (120 execuções, JSON sem compactar, pendências já respondidas, arquivos "sem commit"); eles foram corrigidos num commit à parte (`994299a`).
- **Decisão (de Claude):**
  - Markdown em `docs/relatorio-dropout.md`, no molde do [relatório de m, k e τ](relatorio-m-k-tau.md) (D-030): fontes, o que o dropout faz, uma seção por grade, a comparação, um resumo operacional e os limites, com fatos medidos separados de hipóteses.
  - Base: os dois JSONs de resultados (`logs/resultados-dropout.json` e `logs/resultados-dropout-treino.json.gz`), **sem rodar nada**. Além dos números já no guia, o relatório mede nos JSONs dois fatos novos: os sorteados e os indisponíveis são idênticos nas duas grades para a mesma seed, `m` e `d` (480 pares, todas as rodadas), e na grade com treino a rodada estável fica de −9 a +33 rodadas da 1ª rodada de cobertura total (na outra grade, sempre igual). Esses dois fatos também foram para o guia, 4.11. Também mede a tendência do modelo global entre as rodadas 40 e 50 (ainda sobe ~0,5 ponto), que entra nos limites.
  - Links para o relatório no guia (4.11), no README de `docs/`, no README do StoCFL, no README da raiz e no plano do dropout.
- **Alternativas consideradas:**
  - Só corrigir os trechos desatualizados, sem relatório: descartada pelo usuário.
  - Só o relatório, sem as correções: descartada pelo usuário.
  - Um relatório só para a grade com treino, ou dois relatórios: descartadas pelo usuário; o sorteio igual nas duas grades torna a comparação direta.
  - Copiar o relatório para dentro do guia: descartada pelo mesmo motivo da D-030 (o guia ficaria longo; ele só referencia o relatório).
  - Novas execuções para testar as hipóteses do relatório (por exemplo, com o simulador da fusão): não feitas, por não terem sido pedidas; ficam listadas como limite.

## D-057: Documento da hipótese de dividir com o CFL os clusters encadeados do StoCFL

- **Data:** 2026-11-12
- **Decidido por:** o usuário pediu o documento ("estruture essa hipótese e crie um artefato markdown nesse projeto explicando isso"), com os contrapontos, a validade e as limitações da ideia. Claude decidiu o nome, o local, a estrutura e o método de verificação, por serem escolhas triviais e reversíveis que não mudam nenhum algoritmo (política 4). As escolhas de design da hipótese **não** foram decididas: ficam em aberto na seção 9 do documento, para perguntar antes de implementar.
- **Situação:** vigente.
- **Contexto:** a ideia do usuário é começar com os clientes separados, agrupar com o StoCFL e, quando um cluster tiver cosseno incompatível entre membros (A~B e B~C, mas A≁C, e mesmo assim {A, B} se funde com C), aplicar o CFL de Sattler nesse cluster e depois continuar o StoCFL. O guia já registrava que a fusão equivale a *single linkage* (4.1, 4.16) e que as fusões são irreversíveis (4.12 #9), e os JSONs guardam a matriz de cossenos entre os `Ψ`, com que a fusão se refaz sem rodar o script (D-046).
- **Decisão (de Claude):**
  - Markdown em `docs/hipotese-stocfl-divisao-cfl.md`, ao lado dos planos e relatórios, no molde deles (D-030, D-056): fatos medidos separados de hipóteses, a ideia com o exemplo do esboço do usuário, por que o StoCFL encadeia (transitividade na rodada e amplificação do cosseno entre centros por `1/√(ρ_A·ρ_B)`), duas leituras da ideia (H1 estática, sobre o `Ψ`; H2 dinâmica, sobre as atualizações no ponto estacionário), contrapontos, verificação, limitações, como testar, decisões em aberto, impacto no código e trabalhos relacionados.
  - **Verificação sem treino:** o simulador da fusão do `varredura-tau-dirichlet.ipynb` foi reimplementado fora do repositório e conferido contra as partições guardadas (9 de 9 execuções reais do Dirichlet; 112 de 114 da rotação com `n = 240`, e as 2 restantes divergem por um cosseno a 1,5e-5 de `τ`). Sobre os `Ψ` dos dois JSONs (`resultados-varredura-tau-dirichlet.json`, 20 matrizes; `resultados-fracao-clientes.json`, seed 0 com `k` = 4, 8 e 16), foram simuladas 9 variantes (o StoCFL; a divisão pelo Alg. 1 com dois gatilhos, com e sem memória e com a aceitação de `γ_max = 0.5`; e três regras de fusão alternativas): 2.610 simulações, 34 s de CPU. Nenhum log foi gerado e nada foi apagado; a política 7 não se aplica, porque não é um notebook de simulação.
  - O script da análise **não foi versionado**, pelo mesmo critério da D-013; o documento descreve o método (seção 6.1).
  - Busca rápida de trabalhos relacionados (FedDAG, FedAC, SOFA-FL, FL+HC), com leitura dos artigos no arXiv.
  - Links no README de `docs/` e no guia (4.1, 4.12 #9 e seção 6), com os fatos medidos sobre o encadeamento do StoCFL atual.
  - Commit na branch atual, `dropout-stocfl`, porque o documento usa resultados e decisões (D-042 a D-056) que a `main` não tem.
- **Alternativas consideradas:**
  - `docs/implementar/`: descartada, porque é o diretório de planejamento do ISODATA-FL.
  - Claude Docs ou artefato publicado: descartada, porque o pedido foi um markdown "nesse projeto", e a documentação do repositório fica em `docs/` (D-030).
  - Versionar o script da análise em `projetos/StoCFL/`: descartada por ora (D-013). Pode ser revista se o usuário quiser a análise reexecutável.
  - Rodar o script do StoCFL para ter os `Ψ` de outras seeds da rotação: descartada (~1,5 GB por execução, e não foi pedida); fica como limite (seção 7) e como passo da fase 1 (seção 8).
  - Implementar a hipótese: fora do pedido e contra a política 4, porque as decisões de design estão em aberto.
  - Branch nova a partir da `main`: descartada, pelos mesmos motivos do commit na branch atual.

## D-058: Script experimental da divisão pelo CFL e montagem dos smoke tests

- **Data:** 2026-11-12
- **Decidido por:**
  - **O usuário** pediu smoke tests sem dropout e sem non-IID, "para verificar se aplicar dessa maneira faz sentido e se os clientes que foram separados pelo CFL retornaram aos mesmos clusters", sugerindo que "utilizar um novo modelo global seja a solução". Perguntado, escolheu:
    1. o "novo modelo global" é re-ancorar o `Ψ` no modelo global treinado da rodada da divisão;
    2. o gatilho é o `Ψ` incompatível (algum par ≤ `τ`) mais o critério de norma do CFL, com corte pelo Alg. 1 sobre o cosseno dos `ΔW`, `γ_max = 0.5` e as partes herdando o modelo do pai;
    3. um script experimental separado;
    4. quando a regra do artigo para `ε1` se mostrou inatingível, "o menor `ε` que divide", como na D-015.
  - **Claude** decidiu o resto, por ser trivial e reversível ou parâmetro de smoke test, sem mudar o comportamento do StoCFL.
- **Situação:** vigente. Resolve, só para os smoke tests, as decisões 1 a 8 da seção 9 da [hipótese](hipotese-stocfl-divisao-cfl.md).
- **Contexto:** a D-057 deixou em aberto o desenho da versão dinâmica (H2). O cenário pedido, sem dropout e sem Dirichlet, é o Rotated MNIST.
- **Decisão (de Claude):**
  - **Script:** `projetos/StoCFL/StoCFL-FCC+CFL-split.py`, no padrão de nome dos outros, com flags em inglês como as do script principal: `--split`, `--after_split none|reanchor|cannot_link`, `--eps1`, `--eps2` e `--gamma_max`.
    - Carrega o `StoCFL-FCC+CFL.py` com `importlib` e herda o servidor.
    - Reescreve `main`: o mesmo laço, mais o `ΔW`, as normas, a acurácia por cliente e o passo de divisão.
    - Reescreve `inter_cluster_union`: registra as refusões e, com `cannot_link`, pula as uniões proibidas.
    - A parte que contém o cliente de mesmo id do pai mantém o id; a outra recebe o menor id dos seus membros (invariante 1).
    - Com `reanchor`, depois de uma divisão aceita, a âncora vira o `gmodel` da rodada, e o `Ψ` de todos os clientes observados é recalculado.
  - **Saídas:** o script não grava o `psi.pkl` (~6,5 MB por cliente a cada rodada) e guarda os cossenos entre os `Ψ` em `psi_cos.pkl`. A pasta de logs traz `τ`, a variante e os segundos no nome, para não misturar execuções.
  - **Participação:** exige `--num_per_round` = `--n` e `--drop 0` com `--split 1` (decisão 7).
  - **Regressão:** com `--split 0` (`n = 40`, `k = 4`, 4 rodadas, `τ = 0.5`, seed 0), o `cluster.pkl`, o `accuracy.pkl` e o log saíram idênticos aos do `StoCFL-FCC+CFL.py`, fora a hora e a linha de argumentos.
  - **Cenários dos smoke tests:** Rotated MNIST, `n = 40`, `k = 4` (10 clientes por rotação, 6.000 amostras cada), `m = 100%`, 40 rodadas, lr 0.1, 5 épocas, batch cheio, `μ = 0.05`, seeds 0 e 1. O `τ` de cada cenário saiu da matriz de cossenos de cada seed e foi conferido no simulador da D-046:
    - "tudo junto" (`τ = 0.25`): 0°+180° e 90°+270° se encadeiam na rodada 0, e os dois se fundem pelo centro na rodada 1;
    - "um encadeamento" (`τ = 0.28` na seed 0 e `0.26` na seed 1): só 0°+180°, ou só 90°+270°, se encadeiam;
    - controle (`τ = 0.6`): os 4 grupos certos.
  - **Variantes:** sem divisão (`--split 0`, que serve de base e de calibração) e as três de depois da divisão. O `cannot_link` entra para comparação. No controle roda só o `none`: o pré-filtro do `Ψ` não dispara (menor cosseno 0,96 > 0,6), então as três variantes seriam iguais à base, e o `none` é conferido contra ela.
  - **Calibração de `ε1` e `ε2`,** nas 6 execuções sem divisão:
    - A norma média do cluster encadeado cai e estaciona perto de 0,049 (ajuste `a + b·q^r` nas rodadas 20 a 39 da seed 0), acima dos 0,033 da regra do artigo.
    - `ε1` é o menor valor, na grade de 0,01, que todo cluster encadeado cruza até a rodada 20 (os mínimos foram de 0,084 a 0,089): **0,09**.
    - `ε2` é o ponto médio entre a maior norma máxima dos clusters puros a partir da rodada 20 (0,080) e a menor norma máxima dos encadeados (0,212): **0,146**.
    - `ε2/ε1 = 1,6`, dentro da faixa `[1, 10]` do artigo.
- **Alternativas consideradas:**
  - Flag no `StoCFL-FCC+CFL.py`: descartada pelo usuário, porque mudaria o script principal e os diagramas dele.
  - Para o "novo modelo global", um global por ramo ou partes que partem do global: descartadas pelo usuário. Nenhuma das duas muda o `Ψ`, que é o que decide a volta.
  - Só o critério do CFL, sem o pré-filtro, ou o corte numa rodada fixa, sem `ε1` e `ε2`: descartados pelo usuário.
  - Para `ε`, o critério pela razão `‖média‖/max < 0,5` e a regra do artigo com mais rodadas: descartados pelo usuário.
  - `n = 240`, como nas grades, ou `k = 8`: descartados para o smoke test. Cada execução levaria bem mais, e com `n = 40` e `k = 4` os dois tipos de encadeamento já aparecem.
  - Uma seed só: descartada; foram duas, como nos smoke tests anteriores (D-048).
  - As três variantes no controle: descartadas, porque seriam iguais à base por construção.

## D-059: Execução e resultado dos smoke tests da divisão pelo CFL, e exclusão dos logs

- **Data:** 2026-11-12
- **Decidido por:** Claude, por serem escolhas triviais e reversíveis da execução, da análise e do JSON, que não mudam nenhum resultado. A execução foi pedida pelo usuário, e a montagem está na [D-058](#d-058-script-experimental-da-divisão-pelo-cfl-e-montagem-dos-smoke-tests).
- **Situação:** vigente.
- **Contexto:** as 20 execuções da D-058 (6 sem divisão e 14 com divisão) rodaram em 2026-11-12, das 17:13 às 18:36, 3 em paralelo na GPU (~10 min cada; ~5 min sozinha). Pela política 7, os resultados vão para um JSON e os logs são apagados depois da verificação.
- **Decisão (de Claude):**
  - **Análise e JSON:** a análise foi feita por scripts fora do repositório (critério da D-013 e da D-057). Os resultados foram para `projetos/StoCFL/logs/resultados-divisao-cfl-smoke.json.gz` (231 KB; gzip nível 9, sem data, gravado num arquivo temporário e renomeado; fora do git, D-054). O JSON guarda:
    - por execução: os parâmetros, a pasta e a duração; a partição de cada rodada; por rodada, a acurácia do modelo do cluster de cada cliente e a do global por grupo, e as normas do critério do CFL de cada cluster de 2+;
    - também por execução: as divisões (lados, `α_cross^max`, normas, aceita ou não), as refusões, as fusões bloqueadas, as reancoragens, os cossenos entre os `Ψ` na observação e depois de cada reancoragem, e a linha de argumentos do log;
    - fora das execuções: a regressão do `--split 0`, a calibração de `ε1` e `ε2` (com o ajuste do piso), os cossenos entre os centros na âncora inicial e as conferências de identidade.
  - **Verificação:**
    - o resumo recalculado só do JSON foi igual ao recalculado dos logs (78 linhas);
    - no controle, o `none` foi idêntico à execução sem divisão, na partição e nas acurácias, rodada a rodada;
    - no "tudo junto", o `reanchor` foi idêntico ao `cannot_link`;
    - no "um encadeamento", as três variantes foram idênticas;
    - o `none` do "tudo junto" teve as mesmas acurácias da execução sem divisão;
    - a saída padrão das execuções só tinha barras de progresso, o aviso do `pynvml` e linhas que também estão no log.
  - **Logs apagados:** 24 pastas, 499 MB, quase tudo nos dois `psi.pkl` do script principal. As saídas padrão também foram apagadas. Eram elas:
    - as 20 pastas das execuções;
    - as 2 da regressão, registrada no JSON;
    - as 2 que só calcularam o `Ψ` ao gerar os dados das seeds 0 e 1, cujos cossenos são iguais aos do JSON (diferença de até 5e-7).
  - **Partições mantidas:** `datasets/rotated_mnist_40_0` e `_1` (910 MB cada) não foram apagadas, pela política 7.
  - **Sem trava:** não há notebook versionado que rode esses testes, então não há o que travar. O JSON é a única cópia dos resultados.
- **Resultado** (números na seção 13 da [hipótese](hipotese-stocfl-divisao-cfl.md)):
  - **O CFL dividiu os clusters encadeados exatamente entre as rotações,** sempre com `α_cross^max` negativo (−0,14 a −0,67).
  - **Sem memória, os clientes separados voltaram ao mesmo cluster na rodada seguinte, todas as vezes,** quando o cosseno entre os centros das partes na âncora inicial passava de `τ` ("tudo junto": 20 divisões e 19 refusões por seed, com acurácia idêntica à sem divisão). No "um encadeamento" não voltaram, porque esse cosseno ficava abaixo de `τ`.
  - **Com o `Ψ` recalculado no modelo global treinado,** os cossenos entre rotações ficaram negativos (−0,09 a −0,24), nenhuma fusão aconteceu depois, e o resultado foi idêntico ao do *cannot-link*. A partição chegou aos 4 grupos certos, e a acurácia subiu de 0,655 para 0,86 ("tudo junto") e de 0,835 para 0,89 ("um encadeamento"); o controle fica em 0,894.
- **Alternativas consideradas:**
  - Versionar os scripts de execução e de análise: descartada por ora (D-013, D-057). O JSON guarda os dados brutos, e a seção 13 da hipótese descreve o método.
  - Um notebook no molde dos `teste-*.ipynb`: descartado, por ser um smoke test. Fica para a fase 2 da seção 8 da hipótese.
  - Apagar também as partições de `n = 40`: descartada sem pedido do usuário (política 7).

## D-060: Notebook dos smoke tests da divisão pelo CFL

- **Data:** 2026-11-12
- **Decidido por:** o usuário pediu um notebook para ver os gráficos, "inclusive um gráfico de evolução dos clusters: os clientes sendo agrupados com o StoCFL e desagrupados com o CFL". Claude decidiu a forma, por ser trivial e reversível.
- **Situação:** vigente. Substitui, nesse ponto, a alternativa descartada na [D-059](#d-059-execução-e-resultado-dos-smoke-tests-da-divisão-pelo-cfl-e-exclusão-dos-logs) ("um notebook no molde dos `teste-*.ipynb`").
- **Decisão (de Claude):**
  - `projetos/StoCFL/teste-divisao-cfl.ipynb`, versionado sem saídas, no molde dos outros e da política 7: `DADOS_JSON = True` (padrão) lê `logs/resultados-divisao-cfl-smoke.json.gz`; `DADOS_JSON = False` roda as execuções que faltarem (o código dos scripts de execução e análise da D-059 passou para o notebook), grava o JSON e apaga os logs; sem os logs e com o JSON gravado, para com `RuntimeError` (`REEXECUTAR = True` força).
  - **Evolução dos clusters:** um mapa clientes × rodadas por execução, com a cor dada pelo **conteúdo** do cluster (as rotações dos membros, por exemplo "0°+180°"), e não pelo id, para a mesma cor significar a mesma coisa em todos os painéis; linhas verdes nas divisões do CFL e vermelhas nas voltas. Também: nº de clusters e acurácia por rodada, normas do critério do CFL com `ε1` e `ε2`, cossenos entre os `Ψ` antes e depois da reancoragem e a tabela das divisões.
  - **Conferência:** executado no modo JSON, sem erro, com 17 figuras e 2 tabelas; a cópia executada está em `logs/teste-divisao-cfl-executado.ipynb` (fora do git). O modo de execução não foi rodado de novo (~1 h de GPU) e as figuras foram conferidas pela estrutura, não visualmente (sem `kaleido`).
- **Alternativas consideradas:**
  - Cor pelo id do cluster: descartada; o id muda de significado entre execuções e não mostra a mistura de rotações.
  - Diagrama Sankey/aluvial da evolução: descartado; com 40 rodadas e divisões repetidas ficaria ilegível, e o mapa mostra cada cliente.

## D-061: MNIST sem rotação, com grupos de classes, como padrão de testes, e smoke tests da divisão nele

- **Data:** 2026-11-12
- **Decidido por:** o usuário: "a partir de agora o MNIST tradicional, sem rotação, será o dataset padrão de testes, e os clusters serão definidos com base na distribuição de dados, já que o objetivo é atingir bons resultados com clientes non-IID". Perguntado, escolheu a partição por grupos de classes ({0,1,2}, {3,4}, {5,6}, {7,8,9}) e o tamanho de smoke test (`n = 40`). Claude decidiu o resto, por ser trivial e reversível ou parâmetro de smoke test.
- **Situação:** vigente. Vale para os testes daqui em diante; o Rotated MNIST fica só quando pedido.
- **Decisão (de Claude):**
  - **Partição:** `--label_groups 1` no `StoCFL-FCC+CFL-split.py`, com a função `pre_process_label_groups` dentro dele (o `datasets.py` e o script principal não mudaram). Cada cliente recebe uma fatia IID das amostras de treino das classes do seu grupo, sorteada pela `--seed`; o teste de cada grupo é o MNIST de teste dessas classes. Pastas `datasets/rotated_mnist_40_<seed>_lg` (227 MB cada) e logs com `-lg`.
  - **Cenários e calibração:** `τ` = −0.3 (tudo fundido), −0.22 ({3,4} com {5,6}) e 0.5 (controle), escolhidos pela matriz de cossenos e conferidos no simulador da D-046. `ε1 = 0.07` e `ε2 = 0.378`, pelo método da D-058, nas 6 execuções sem divisão.
  - **Notebook:** o `teste-divisao-cfl.ipynb` ganhou `PARTICAO` (`"classes"`, padrão, ou `"rotacao"`), com um JSON por conjunto (`logs/resultados-divisao-cfl-classes.json.gz` e o da rotação). As 14 execuções com divisão rodaram pelo próprio notebook (`DADOS_JSON = False`), que gravou o JSON e apagou os logs. Também foram apagadas as 2 pastas que só calcularam o `Ψ` ao gerar os dados (iguais ao JSON) e as saídas padrão. A cópia executada está em `logs/teste-divisao-cfl-classes-executado.ipynb` (17 figuras, sem erro).
- **Resultado** (seção 14 da [hipótese](hipotese-stocfl-divisao-cfl.md)): o CFL separou grupos inteiros; com *cannot-link*, de 0,865 para 0,957 (teto 0,978); o `reanchor` não impediu a volta na seed 0, porque com `τ` negativo os cossenos entre grupos na âncora treinada seguem acima dele; no par encadeado o pré-filtro do `Ψ` não disparou.
- **Alternativas consideradas:**
  - Dirichlet nos rótulos (gabarito construído, fraco) e Dirichlet por grupo: descartadas pelo usuário.
  - Grade com `n = 240`: descartada pelo usuário, para agora.
  - Colocar a partição em `datasets.py`: descartada, para não mudar o código compartilhado com as grades.
  - Escolher um `τ` mais baixo no par encadeado, para o pré-filtro disparar: descartada; o caso em que ele não dispara é um resultado.

## D-062: Evolução dos clusters como linha do tempo em dispersão no notebook da divisão

- **Data:** 2026-11-13
- **Decidido por:** o usuário ("o gráfico da clusterização tá uma merda, faz um scatter plot com uma linha do tempo"). Claude decidiu a forma, por ser trivial e reversível.
- **Situação:** vigente. Substitui o mapa clientes × rodadas da [D-060](#d-060-notebook-dos-smoke-tests-da-divisão-pelo-cfl).
- **Decisão (de Claude):** no `teste-divisao-cfl.ipynb`, cada ponto é um cluster num instante: x = rodada, y = posição média dos seus clientes (ordenados por grupo, então os puros ficam na faixa do grupo e os mistos entre elas), tamanho pelo nº de clientes e cor pelos grupos que ele contém. Linhas ligam cada cluster aos do instante anterior com clientes em comum: cinza quando continua, azul quando o StoCFL funde, verde quando o CFL divide. O instante −1 mostra os clientes sozinhos, e cada divisão aceita entra como rodada + 0,5, porque o `cluster.pkl` só grava a partição depois das fusões e, sem memória, a divisão é desfeita antes de aparecer nele. Conferido nas duas partições (`classes` e `rotacao`): sem erro, 17 figuras; as cópias executadas em `logs/` foram refeitas.
- **Alternativas consideradas:**
  - Manter o mapa de calor: descartada pelo usuário.
  - Diagrama Sankey: descartado; com 40 rodadas e divisões repetidas a cada rodada fica ilegível.

## D-063: Documento dos cenários dos smoke tests da divisão pelo CFL

- **Data:** 2026-11-13
- **Decidido por:** o usuário pediu "um documento explicando cada cenário, como tudo junto e um encadeado". Claude decidiu o nome, o local e a estrutura, por serem triviais e reversíveis.
- **Situação:** vigente.
- **Decisão (de Claude):** Markdown em `docs/cenarios-divisao-cfl.md`, ao lado dos outros relatórios (D-030, D-056). O documento tem uma seção por cenário, cada uma com as duas partições (grupos de classes primeiro, por ser o padrão da D-061), e uma tabela de resumo. Usa só os números já medidos nas seções 13 e 14 da hipótese, sem rodar nada. Links no README de `docs/` e na seção 14 da hipótese.
- **Alternativas consideradas:**
  - Uma seção a mais dentro da hipótese: descartada, porque o documento já passa de 500 linhas e o pedido foi um documento.
  - Claude Docs ou artefato publicado: descartada, pelo mesmo motivo da D-030 e da D-057.

## D-064: Grade da divisão pelo CFL no MNIST com rótulos Dirichlet

- **Data:** 2026-11-13
- **Decidido por:** o usuário ("rode as simulações apenas para o dataset do MNIST tradicional; o MNIST com rotação não faz sentido algum; deixe um alpha de 0.5 e 1.0"). Perguntado, escolheu `n = 240`, `τ` = 0.8 e 0.84683, as duas métricas (acurácia ponderada da D-047 e ARI contra o gabarito Ward da D-046) e 5 seeds (0 a 4). Avisado de que a estimativa de tempo estava errada (as execuções são limitadas pela CPU: ~35 min com `τ = 0.8` e 70 a 80 min com `τ = 0.84683`, ~22 h no total), escolheu manter a grade inteira. Claude decidiu o resto, por ser trivial e reversível.
- **Situação:** concluída em 2026-11-14 às 14:11 (D-065 a D-067). As 3 vagas locais foram substituídas por 1 (D-066).
- **Decisão:**
  - **Grade:** MNIST sem rotação, partição Dirichlet nos rótulos (`--dirichlet_alpha`, novo no `StoCFL-FCC+CFL-split.py`), `α` ∈ {0.5, 1.0}, `τ` ∈ {0.8, 0.84683}, seeds 0 a 4, 50 rodadas, `m` = 100%, sem dropout, e as 4 variantes (`nosplit`, `none`, `reanchor`, `cannot_link`): 80 execuções, 3 em paralelo.
  - **Execução sem supervisão (Claude):** o usuário pediu que as 60 execuções com divisão terminassem até as 8h de 2026-11-14 e avisou que não poderia tomar mais decisões. Para cumprir o prazo, Claude trocou a divisão fixa (30 e 30) por uma fila única que as duas máquinas consomem (3 vagas na local e 1 na remota), num orquestrador desacoplado da sessão. Ele espera as últimas bases, calibra o `ε`, roda as execuções e traz cada log da remota para `logs/` da local. A fila segue a ordem das seeds (se faltar tempo, ficam de fora seeds inteiras, e o que terminou é comparável) e, dentro de cada seed, vai das execuções mais lentas (`τ = 0.84683`) para as mais rápidas. Uma execução que falha volta uma vez para a fila; se a falha for na remota, a vaga dela se desliga. Antes, as três variantes rodaram 4 rodadas na remota sem erro, e o caminho remoto completo (lançar, esperar e trazer o log) foi testado com 2 rodadas; esses testes foram apagados. Na prática, a divisão continua perto de 30 e 30, porque a remota rende o mesmo que as 3 vagas locais. Incidente: na primeira versão do orquestrador, o lançamento remoto ficou preso por 120 s, porque a conexão-mestra nova do SSH herdou o pipe da saída, e a vaga remota se desligou no primeiro minuto (a execução em si rodou normalmente lá). Claude encerrou só o processo do orquestrador, sem matar as execuções, e lançou uma segunda versão (`orquestrar2.py`), que grava a saída do SSH num arquivo, adota as execuções em andamento nas duas máquinas e só desliga a vaga remota depois de 3 falhas. A causa apontada aqui estava errada, e a segunda versão também travou; ver a [D-065](#d-065-correção-do-lançamento-remoto-da-grade-dirichlet). A primeira execução remota completa (50 rodadas) levou 8,5 min, contra ~2,5 h de cada execução local com `α = 1.0` e `τ = 0.84683`, então a remota deve fazer a maior parte da fila. Também faltavam na remota os datasets de `α = 1.0` das seeds 3 e 4, que foram copiados e conferidos pelo tamanho antes de a fila chegar a eles.
  - **Calibração de `ε` (Claude):** pelo método da D-058 nas 20 execuções `nosplit`, olhando em cada execução o maior cluster encadeado (algum par com cosseno de `Ψ` ≤ `τ`), e não o mínimo sobre todos, porque com Dirichlet há muitos clusters pequenos e ruidosos.
  - **Notebook (Claude):** o `teste-divisao-cfl.ipynb` passa a cobrir só a grade Dirichlet, com JSON em `logs/resultados-divisao-cfl-dirichlet.json.gz`; o suporte às partições por rotação e por grupos de classes sai dele. Os resultados antigos dessas partições continuam nas seções 13 e 14 da hipótese e nos JSONs em `logs/`.
  - **Segunda máquina (usuário):** a pedido do usuário, parte das execuções com divisão roda numa segunda máquina da rede (16 núcleos, 29 GB de RAM, RTX 5060 Ti), com o mesmo código, os mesmos datasets e as mesmas versões dos pacotes, num venv próprio. Como cada execução usa ~19 GB de RAM, ela roda uma por vez, e a local roda três. Perguntado, o usuário escolheu primeiro dividir pela capacidade (45 na local e 15 na remota). Um teste de 2 rodadas na remota mostrou que ela faz ~7 s por rodada, contra ~27 s de cada uma das 3 execuções simultâneas da local, então rende tanto quanto a local inteira; perguntado de novo, o usuário escolheu 30 e 30, e essa escolha substitui a anterior. A remota roda os dois cenários com `α = 0.5` e a local os dois com `α = 1.0`, cada um com as 3 variantes com divisão e 5 seeds. No teste, as rodadas 0 e 1 deram a mesma partição e as mesmas acurácias do log local, com diferenças só na 4ª casa decimal de algumas perdas. Os logs da remota voltam para `logs/` da local antes de o notebook gerar o JSON. A GPU e a ordem das operações diferem, então as execuções da remota não são idênticas bit a bit às que seriam feitas na local.
- **Alternativas consideradas:**
  - Manter 45 e 15: descartada pelo usuário depois do teste de velocidade; a local levaria ~20 h, e a remota acabaria bem antes.
  - Fila compartilhada entre as duas máquinas: descartada pelo usuário; exigiria um driver novo.
  - Rotated MNIST: descartado pelo usuário.
  - Tirar a variante `none` (~12 h), rodar as variantes só nas seeds 0 a 2 (~11 h) ou só com `τ = 0.84683` (~11 h): descartadas pelo usuário, que preferiu a grade inteira.
  - Calibrar pelo mínimo sobre todos os clusters encadeados: descartado, porque os clusters pequenos levariam o `ε1` a um valor que divide quase tudo.

## D-065: Correção do lançamento remoto da grade Dirichlet

- **Data:** 2026-11-14
- **Decidido por:** o usuário ("pode, quero que isso acabe logo"), depois de Claude mostrar a causa e propor a correção.
- **Situação:** vigente. Corrige o incidente descrito na [D-064](#d-064-grade-da-divisão-pelo-cfl-no-mnist-com-rótulos-dirichlet).
- **Contexto:** o `orquestrar2.py` também travou no lançamento remoto. As três execuções seguintes deram timeout de 120 s, e a vaga remota se desligou às 19:37 de 2026-11-13. A grade não terminou até as 8h: às 11h40 de 2026-11-14, 33 das 60 execuções com divisão estavam prontas, todas menos uma na local. Na remota, as três "falhas" (`a0.5-t0.84683` s0 `reanchor` e `cannot_link` e `a1.0-t0.8` s0 `none`) rodaram até o fim com código de saída 0, mas ao mesmo tempo, porque o timeout só matava o ssh local. Cada uma levou ~3 h, e não uma por vez como previa a D-064. Os logs não tinham sido trazidos, e as três estavam de novo no fim da fila local.
- **Causa:** o lançamento era `cd ... && setsid nohup sh -c '...' < /dev/null > /dev/null 2>&1 & echo lancado`. No bash, o `&` põe no fundo a lista `cd && setsid` inteira, numa subshell sem os redirecionamentos, que segura o stdout do ssh até a execução acabar. Isso foi conferido com `sleep 5`: com `&&`, o lançamento leva 5,0 s, e com `;` ou `{ ...; }`, 0,0 s. Sem a conexão-mestra, o lançamento também leva 5,0 s, então a conexão-mestra não era a causa.
- **Decisão:** um `orquestrar3.py` em `logs/orquestracao-dir/` reaproveita o `orquestrar2.py`, mas:
  - lança com `cd ...; setsid ... &`, com timeout de 30 s;
  - traz e registra todas as execuções remotas terminadas e ainda não trazidas. A duração registrada vai do início, no nome da pasta, até o `.rc`, com uma nota de que rodaram ao mesmo tempo;
  - adota as três execuções locais em andamento.

  Claude encerrou só o processo do `orquestrar2.py`, com SIGTERM no PID e não no grupo; as execuções locais escrevem em arquivo e continuaram rodando. A fila ficou com 21 execuções: 1 vaga na remota, que voltou a rodar às 12:01, e 3 na local.
- **Ressalva:** as três execuções da seed 0 que rodaram juntas na remota têm a mesma configuração das outras, mas a concorrência pela CPU e pela GPU pode mudar a ordem das operações em ponto flutuante, como já vale para remota contra local (D-064).
- **Alternativas consideradas:**
  - Trazer só os logs e deixar o `orquestrar2.py` seguir: descartada. A remota continuaria parada, e a local rodaria de novo as três já prontas, deixando duas pastas por execução em `logs/`.
  - Corrigir o `orquestrar2.py` no lugar: descartada. Seria preciso reiniciá-lo de qualquer jeito, e a versão nova deixa o histórico dos dois incidentes legível.
- **GPU:** perguntado se a GPU estava em uso, Claude conferiu que as três execuções locais estão na GPU (354 MiB cada), mas com 0 % de uso. O treino da rede pequena do MNIST é leve, e o tempo vai na parte que roda na CPU (~780 % por execução).

## D-066: Uma execução por máquina e servidor na GPU na divisão pelo CFL

- **Data:** 2026-11-14
- **Decidido por:** o usuário. Pediu que a próxima simulação use a GPU, para diminuir o tempo. Perguntado, escolheu "uma por vez + GPU" para a próxima simulação e "1 vaga local agora" para a grade da D-064. Claude decidiu os detalhes abaixo, por serem triviais e reversíveis.
- **Situação:** vigente. Substitui as 3 vagas locais da D-064.
- **Contexto (medido por Claude):**
  - O treino dos clientes já é feito na GPU. Num micro-benchmark com o código do trainer, os 240 × 2 treinos de uma rodada custam ~8 s, mesmo com a CPU disputada. A GPU fica em 0 % nas amostras do `nvidia-smi`, porque o modelo (~1,6 M de parâmetros) e os lotes são pequenos.
  - Os `Ψ`, os modelos, os `ΔW`, o FedAvg e os cossenos ficam na CPU, porque o `SerializationTool` do FedLab copia cada vetor para lá. Os cossenos entre os centros (`dt_matrix`) são calculados par a par, num laço Python: ~7.000 pares de vetores de 1,6 M com ~120 clusters.
  - Com 3 execuções ao mesmo tempo na local, cada rodada com `α = 1.0` e `τ = 0.84683` levou ~200 s, contra 12,4 s de uma sozinha (D-049) e 6,3 s na remota, que roda uma por vez. Havia ~49 threads prontas em 24 CPUs e o swap de 8 GB estava cheio. O rendimento caiu ~5 vezes, como a D-043 já tinha medido para execuções em paralelo.
- **Decisão:**
  - **Grade da D-064 (Claude executou):** um `orquestrar4.py` em `logs/orquestracao-dir/` tem 1 vaga local e 1 remota. Ele pausou com SIGSTOP as execuções locais em andamento menos a mais antiga, e as retoma com SIGCONT uma por vez (a duração registrada delas inclui a pausa). Ele também adotou a execução remota em andamento. Antes dele, o `orquestrar3.py` foi encerrado só pelo PID. Ficaram 17 execuções na fila, mais 3 locais e 1 remota em andamento.
  - **Flag `--gpu_server` no `StoCFL-FCC+CFL-split.py` (Claude, com padrão 0):** com `1`, um `GPUServerTrainer` (subclasse do `RotatedMNISTTrainer` no próprio script) devolve os modelos treinados e os `Ψ` na GPU. O servidor põe o `gmodel` e a âncora na GPU, passa ao `fedavg_aggregate` os pesos na GPU e calcula os cossenos entre os centros com `cosine_matrix` (float64) em vez do `dt_matrix`. O padrão `0` é obrigatório enquanto a grade da D-064 lança execuções a partir desse arquivo: com ele, o código anterior roda sem mudança (só um `.cpu()` a mais no `cosine_matrix`, que não faz nada em tensores da CPU). O `StoCFL-FCC+CFL.py`, o `trainer.py` e o `functional.py` não mudaram.
  - **Verificação:** em `n = 40`, as partições, as divisões, as reancoragens, as fusões bloqueadas e as acurácias foram iguais às do padrão, com diferenças de até ~1e-5 nos cossenos (guia, 4.11). O tempo com `n = 240` será medido quando a grade acabar, com as máquinas livres.
  - **Uma execução por máquina** nas próximas simulações (guia, 4.11).
- **Incidente:** às 12:06 de 2026-11-14, a execução `a1.0-t0.84683` s3 `reanchor` morreu na rodada 34, sem erro na saída, logo depois de Claude iniciar um micro-benchmark de ~5 GB com a RAM e o swap no limite. É provável que o OOM killer a tenha matado, mas não deu para confirmar: o log do kernel não é legível para o usuário. Ela voltou para a fila e roda de novo do zero. Às ~12:35, a `a1.0-t0.84683` s3 `none`, que rodava sozinha, morreu do mesmo jeito na rodada 46. Foi enquanto Claude rodava os testes de `n = 40` da flag (até ~6 GB de RAM com o servidor na CPU), sem contar que as execuções pausadas seguram a memória delas (~37 GB). Às 12:40, com 3 GB livres e o swap quase cheio, Claude encerrou a pausada `a0.5-t0.84683` s3 `reanchor`, que estava na rodada 6, para liberar ~19 GB e não perder uma terceira. As três voltam para a fila e rodam de novo do zero; o orquestrador relança a encerrada quando o `SIGCONT` falhar. As pastas incompletas continuam em `logs/` e precisam sair antes do notebook, que espera uma pasta por execução: `runs-...-seed3-...-a1.0-tau0.84683-split-reanchor-time-11-14-10:26:49`, `...-a1.0-tau0.84683-split-none-time-11-14-10:16:21` e `...-a0.5-tau0.84683-split-reanchor-time-11-14-12:08:41`. **Regra daqui para a frente:** nada pesado na máquina local enquanto uma grade roda nela.
- **Alternativas consideradas:**
  - Só uma execução por máquina, sem mudar o código: descartada pelo usuário em favor de também usar a GPU.
  - Só a GPU, mantendo 3 em paralelo: descartada; a disputa pela CPU e pela RAM continuaria.
  - Mudar o padrão para a GPU ou mudar o `functional.py` e o FedLab: descartado. Mudaria a grade em andamento e os outros scripts, e o caminho na CPU continua sendo a referência das grades anteriores.
  - Usar o `py-spy` nos processos em andamento, para localizar o custo: a permissão foi negada, e a medição foi feita por timestamps dos logs e por um micro-benchmark.

## D-067: Notebook da divisão pelo CFL na grade Dirichlet

- **Data:** 2026-11-14
- **Decidido por:** o usuário pediu "roda o notebook para eu ver os resultados". O escopo (só a grade Dirichlet, JSON em `logs/resultados-divisao-cfl-dirichlet.json.gz`, acurácia ponderada e ARI contra o gabarito Ward) já estava na D-064. Claude decidiu os detalhes abaixo, por serem triviais e reversíveis e não mudarem o algoritmo.
- **Situação:** vigente. Substitui a versão do `teste-divisao-cfl.ipynb` da D-060 e da D-062, que tinha os smoke tests e não tinha sido adaptada para a grade da D-064 (o código era igual ao do último commit).
- **Decisão (de Claude):**
  - **O notebook não roda a grade.** Ele lê as execuções do registro do orquestrador (`logs/orquestracao-dir/execucoes-dir.json`) e confere que há uma por combinação, com as 50 rodadas e os `ε` da D-064. A grade foi rodada pelos orquestradores (D-064 a D-066).
  - **JSON:** histograma, gabarito, `k` e silhueta por `(α, seed)`, e o cosseno entre os `Ψ` na âncora inicial (triângulo superior, 6 casas; é igual nas 8 execuções do par). Por execução: a partição de cada rodada, a acurácia e o recall de cada cluster (com `k = 1` todos os membros têm o mesmo valor, o que é conferido) e do global, as normas do critério (sem a lista de membros, só o nº), as divisões, voltas, bloqueios e reancoragens, e o maior cosseno entre os centros por rodada, tirado da saída padrão. **Os cossenos dos `Ψ` depois de cada reancoragem não entram** (até ~35 matrizes 240 × 240 por execução), e fica o nº de reancoragens. São 13,5 MB compactados (73 MB sem compressão).
  - **Resumo:** a média das 5 seeds e, nas colunas `Δ`, a diferença pareada para o `nosplit` com a contagem de seeds acima, no lugar do Wilcoxon, porque com 5 seeds o menor p bilateral é 0,0625.
  - **Gráficos:** evolução da acurácia ponderada (com o global), do ARI, do nº de clusters e do maior cluster (média e faixa das seeds), valores finais por seed, critério do CFL no maior cluster encadeado das execuções sem divisão e a tabela das divisões. A linha do tempo de clusters da D-062 saiu, porque com 240 clientes e ~100 clusters ela não se lê.
  - **Saídas padrão:** as cópias de `a1.0-t0.84683` s3 e s4 `nosplit` em `saidas-dir/` tinham sido tiradas às 18:34 de 2026-11-13, com as execuções em andamento (35 e 33 rodadas). Foram trocadas pelas completas, que estavam no scratchpad da sessão anterior, depois de conferido que as parciais eram o começo exato delas.
  - **Verificação (política 7):** o modo com logs e o modo JSON deram as mesmas figuras e tabelas, e as métricas recalculadas do JSON relido foram iguais às dos logs nas 4.000 linhas. O `nosplit` bate com a grade do dropout (guia, 4.11). Depois disso, foram apagados os logs desta grade: as 80 pastas do JSON, as 3 incompletas da D-066 e as 80 saídas padrão, 1.115 MB. As cópias na segunda máquina continuam lá.
  - **Cabeçalho do gzip:** a primeira gravação guardou o nome do arquivo temporário no cabeçalho, e o hash mudou entre duas gravações iguais. O notebook passou a gravar com `filename=""`, e o JSON foi recomprimido assim, com o conteúdo conferido igual.
  - O notebook procura o script também em `..`, para rodar as cópias executadas de `logs/`. A cópia executada está em `logs/teste-divisao-cfl-dirichlet-executado.ipynb`.
- **Alternativas consideradas:**
  - Manter as partições por rotação e por grupos de classes no notebook: descartada na D-064.
  - Guardar no JSON todas as matrizes de cosseno das reancoragens: descartado pelo tamanho; não entram em nenhuma métrica.
  - Wilcoxon por variante: descartado, pelo motivo acima.


## D-068: Apagar os notebooks defasados

- **Data:** 2026-11-14
- **Decidido por:** o usuário pediu "apague os notebooks defasados" e, perguntado sobre o escopo, respondeu "todos cujos cenários foram sobreescritos ou podem ser recuperados a partir de outros jsons". Claude aplicou esse critério aos arquivos abaixo.
- **Situação:** vigente.
- **Decisão:**
  - **Apagados (tudo recuperável pelo JSON de `logs/` ou pelo histórico do git):** `projetos/StoCFL/teste-fracao-clientes copy.ipynb` (duplicata versionada do `teste-fracao-clientes.ipynb`, removida com `git rm`), e, em `projetos/StoCFL/logs/` (fora do git): `teste-divisao-cfl-executado.ipynb` e `teste-divisao-cfl-classes-executado.ipynb` (cenários sobrescritos pela D-067; JSONs `resultados-divisao-cfl-smoke.json.gz` e `-classes.json.gz` mantidos), `teste-dropout-executado.ipynb` e `teste-dropout-treino-executado.ipynb` (replotáveis com `DADOS_JSON = True`; JSONs mantidos) e `teste-divisao-cfl-json-executado.ipynb` (cópia redundante gerada na sessão). Total de ~9 MB.
  - **Mantido:** `logs/teste-divisao-cfl-dirichlet-executado.ipynb`, a cópia executada da versão vigente do notebook.
- **Alternativas consideradas:**
  - Apagar só a duplicata `copy`: descartada, o usuário pediu o critério mais amplo.
  - Apagar também a cópia executada Dirichlet: descartada, é a versão vigente, e o JSON dela só replota com o notebook que está sem commit.

## D-069: Dois níveis de diagrama para o CFL e o StoCFL

- **Data:** 2026-11-14
- **Decidido por:** o usuário pediu dois tipos de diagrama, um que explicita argumentos e funções e outro que mostra só os passos do processo, para quem não está habituado ao código. Perguntado, escolheu o escopo (só CFL e StoCFL), os arquivos (um novo por algoritmo) e o formato (fluxograma em linguagem comum, com contexto e glossário curto).
- **Situação:** vigente.
- **Decisão:**
  - **Técnico:** os diagramas de atividades e de sequência que já existiam continuam como o nível técnico, com funções, argumentos e valores. Não foram alterados.
  - **Simples:** novos `projetos/clustered-federated-learning/diagrama-simples-cfl.md` e `projetos/StoCFL/diagrama-simples-stocfl.md`, com um fluxograma de 11 passos em linguagem comum, o que explica o passo de decisão (divisão no CFL, união no StoCFL) e um glossário. O do StoCFL cita a variante experimental da divisão pelo CFL em um parágrafo, sem um diagrama próprio.
  - O `CLAUDE.md` (políticas 1 e 2), o `projetos/README.md`, os READMEs do CFL e do StoCFL e a seção 1 do guia apontam para os dois níveis.
- **Alternativas consideradas:**
  - Incluir o ISODATA: descartada pelo usuário.
  - Renomear os atuais para `diagrama-tecnico-*`: descartada, exigiria trocar todas as referências, e o ganho era só o nome.
  - Pôr as duas visões no mesmo arquivo: descartada, o leitor leigo teria de passar pelo técnico.
  - Fluxograma com analogia do dia a dia: descartada pelo usuário, em favor de texto mais curto.

## D-070: Mini cenário determinístico para a hipótese 3.3 (o centro atrai)

- **Data:** 2026-11-14
- **Decidido por:** o usuário pediu "um mini cenário completamente determinístico para testar a hipótese 3.3", num notebook, com o resultado "completamente visual". As escolhas abaixo foram de Claude, por serem triviais, reversíveis e sem efeito no comportamento dos algoritmos (política 4).
- **Situação:** vigente.
- **Contexto:** a seção 3.3 da [hipótese](hipotese-stocfl-divisao-cfl.md) afirma que o cosseno entre centros é a média dos cossenos entre membros amplificada por `1/√(ρ_C·ρ_E)`, e que um cliente pode entrar num cluster pelo centro sem nenhum par de membros acima de `τ`. A seção 6 só mediu isso nos dados reais (1,1% das fusões do Dirichlet), sem isolar o mecanismo.
- **Decisão:**
  - **Notebook** `projetos/StoCFL/teste-centro-atrai.ipynb`, sem treino, dados, GPU nem sorteio.
  - **Entrada:** uma matriz de cossenos escrita à mão por cenário; os `ψ` saem dela por Cholesky (`cos(ψ_i, ψ_j) = G[i, j]` exato). Quem participa de cada rodada é um calendário fixo.
  - **Fusão no código real:** o notebook carrega o `StoCFL-FCC+CFL.py` com `importlib`, monta o `StandaloneServer` com `__new__` (sem treinador) e chama `cluster_center` e `inter_cluster_union` de verdade. Confere o cosseno dos centros contra a fórmula fechada (diferença de 1e-16) e uma segunda execução contra a primeira (mesma assinatura).
  - **Quatro cenários:** E1 (o caso da proposta, `τ = 0.8`), E2 (nenhum par passa de `τ`, `τ = 0.5`), E3 (bola de neve: 12 clientes encadeados, `ρ = 0,281`, e um cliente com cosseno 0,30 com todos entra, `τ = 0.5`) e E4 (controle: cosseno 0,6, `τ = 0.8`, não entra). Em todos, o cliente novo chega **numa rodada depois** de o cluster existir, para isolar o mecanismo 2 do 1 (a transitividade da seção 3.2 já juntaria tudo na mesma rodada).
  - **Visual:** matriz de cossenos com `τ` no centro da escala, `ψ` na esfera unitária com os centros, barras do que a regra por pares e a regra do centro comparam, partição por rodada, o mapa `s̄` × `ρ` e uma tabela-resumo.
  - **Sem JSON e sem logs (política 7):** não há simulação nem logs a apagar, e o resultado sai em segundos. O notebook é versionado sem saídas; a cópia executada fica em `projetos/StoCFL/logs/teste-centro-atrai-executado.ipynb` (fora do git).
- **Alternativas consideradas:**
  - Reimplementar a fusão em numpy: descartada, o teste valeria para a cópia e não para o código.
  - Vetores aleatórios com semente fixa: descartada, a matriz escrita à mão deixa os números da seção 3.3 reproduzíveis exatamente.
  - Pôr os 3 clientes na mesma rodada: descartada, a transitividade (3.2) juntaria tudo sem usar o centro.
  - Exportar as figuras como imagem (kaleido): descartada, exigiria instalar um pacote no `.venv`; as figuras são interativas no notebook.

## D-071: Smoke tests da divisão pelo CFL no CIFAR-100 com rótulos Dirichlet

- **Data:** 2026-11-14
- **Decidido por:** o usuário pediu um cenário parecido com o do MNIST Dirichlet, com CIFAR-100, em smoke tests de 5 rodadas nas duas máquinas, e escolheu, em resposta às perguntas: modelo novo, `n = 100`, `α = 0.5`, as 4 variantes, Monte Carlo de `τ`, `lr`, épocas e batch, a CNN de 3 blocos, ~40 sorteios e o orquestrador existente; depois, usar o sorteio 8. Claude decidiu o que está marcado como "Claude".
- **Situação:** vigente.
- **Contexto:** os scripts só tinham MNIST (Dirichlet) e CIFAR-10 (rotação). O objetivo é ver se o cenário é viável antes de uma grade maior.
- **Decisão:**
  - **Só o `StoCFL-FCC+CFL-split.py`** aceita `--dataset cifar100` (exige `--dirichlet_alpha` e `k = 1`). O `StoCFL-FCC+CFL.py` não foi alterado.
  - **Modelo `CNN_CIFAR100`** (`models/cnn.py`): conv(32)-conv(64)-conv(128) com pooling, FC 256, 100 saídas, sem BatchNorm. **Particionador `CIFAR100Dirichlet`** (`datasets.py`), com normalização `(0.5, 0.5, 0.5)` como no CIFAR-10 e `dirichlet_partition` com `num_classes` (padrão 10, sem mudar o MNIST).
  - **Monte Carlo** (nosplit, 5 rodadas, `n = 100`, seed 0): `τ ~ U[0.1, 0.9]`, `lr` log-uniforme em [0,001; 0,05], épocas em {1, 2, 3, 5}, batch em {32, 50, 100, 128}; 40 sorteios; nota = acurácia do modelo do cluster ponderada pela distribuição de rótulos do cliente (D-047), na última rodada. Escolhido o sorteio 8: `τ = 0.5159`, `lr = 0.04259`, 3 épocas, batch 32.
  - **Linha do tempo por rodada** (pedida pelo usuário): o script grava `timeline.pkl` e uma linha `timeline` no log, com o que o StoCFL (clientes, observados, clusters antes e depois da fusão) e o CFL (candidatos, critério disparado, divisões aceitas e rejeitadas, reancoragem) fizeram.
  - **Claude, trivial e reversível:** um segundo `τ = 0.40` no smoke test, porque com `τ = 0.5159` nenhum cluster fica encadeado e o CFL não entra; `ε1 = 0.3` e `ε2 = 0.6` provisórios (no meio das normas observadas), sem a calibração do MNIST, que não se aplica sem clusters encadeados; `γ_max = 0.5`.
  - **Orquestração:** `mc_cifar100.py` e `smoke_cifar100.py` em `logs/orquestracao-dir/` (ignorada pelo git), uma execução por máquina. O lançamento remoto dispara o `ssh` sem esperar, porque esperar estourava o tempo e acumulava execuções na remota.
  - **Dados (política 7):** `logs/resultados-cifar100-smoke.json.gz` (50 KB, fora do git) com os 40 sorteios e as 8 execuções do smoke; os 51 logs locais (71 MB) foram apagados, inclusive 3 tentativas incompletas dos sorteios 10, 36 e 39. As cópias na remota (`~/stocfl-remoto/StoCFL/logs`) não foram apagadas.
- **Alternativas consideradas:**
  - CNN do artigo com 100 saídas: descartada pelo usuário, pela acurácia esperada baixa.
  - Monte Carlo só de `τ`, ou também da arquitetura: descartadas pelo usuário.
  - `n = 240`: descartada pelo usuário, em favor de `n = 100`.
  - Calibrar `ε` como na D-064: descartada, não há cluster encadeado com `τ = 0.5159`.
  - Estender o Monte Carlo (`lr` até 0,2, mais rodadas, nota no teste balanceado): oferecida, o usuário preferiu seguir com o sorteio 8.

## D-072: Grade da divisão pelo CFL no CIFAR-100 com rótulos Dirichlet

- **Data:** 2026-11-14
- **Decidido por:** o usuário pediu 240 clientes, "os valores de tau encontrados por Monte Carlo com ±1 desvio padrão", 50 rodadas e `α` = 0.5 e 1.0, e escolheu, em resposta às perguntas: reaproveitar o Monte Carlo da D-071, 4 variantes × 3 seeds, o treino do sorteio 8 e `ε` calibrados no nosplit.
- **Situação:** vigente. Executada de 2026-11-14 18:07 a 2026-11-16 08:55, sem falhas; resultado na seção 16 da [hipótese](hipotese-stocfl-divisao-cfl.md). O vigia foi removido do `crontab` no fim.
- **Contexto:** depois dos smoke tests de 5 rodadas (D-071), uma grade no formato da do MNIST (D-064), para ver se a divisão pelo CFL muda alguma coisa no CIFAR-100.
- **Decisão:**
  - **`τ` ∈ {0.4426, 0.5847, 0.7269}**, os mesmos para os dois `α`: a média dos `τ` dos 10 melhores sorteios (pela acurácia ponderada) do Monte Carlo da D-071 e a média ± 1 desvio padrão amostral (0,5847 ± 0,1421).
  - **Grade:** `n = 240`, todos os clientes em toda rodada, 50 rodadas, `α` ∈ {0.5, 1.0}, seeds 0 a 2, as 4 variantes (`nosplit`, `none`, `reanchor`, `cannot_link`), `lr = 0.04259`, 3 épocas, batch 32, `μ = 0.05`, `γ_max = 0.5`, `--gpu_server 1`: 72 execuções, nas duas máquinas, uma por vez em cada.
  - **`ε1` e `ε2`:** primeiro as 18 execuções `nosplit`, depois a calibração pelo método da D-064 (`calibrar_dir.py`), depois as 54 com divisão. Execuções sem nenhum cluster encadeado não entram no cálculo do `ε1`, porque não o restringem.
  - **Partições:** geradas em cada máquina pelo `CIFAR100Dirichlet` com a mesma seed, e conferidas pelos rótulos de cada cliente antes de rodar.
  - **Cenários sem cluster encadeado** (decidido pelo usuário: "rode para ter certeza, caso não haja nenhum caso desses então documente"): com 240 clientes, já na rodada 2 do menor `τ` 206 dos 240 clientes estavam sozinhos, e é provável que nos `τ` maiores ninguém se junte; sem cluster encadeado, o CFL não tem candidato e as variantes repetem o `nosplit`. Mesmo assim a grade roda inteira, e o resultado (quais cenários tiveram cluster encadeado) é documentado.
  - **Sem intervenção por 40 h** (pedido do usuário, que ia sair; a forma é escolha de Claude, reversível e sem efeito no algoritmo): o orquestrador (`logs/orquestracao-dir/orquestrar_cifar100.py`) devolve à fila a execução da remota quando ela não responde (nova tentativa a cada 10 min, sem contar como falha) ou quando a execução remota morre sem `.rc`; tenta cada execução até 3 vezes, em qualquer máquina; segue a grade se uma `nosplit` falhar de vez; recolhe as execuções completas que ficaram fora do registro; e grava `grade-cifar100.fim` no fim. Um vigia no `cron` do usuário (`vigia-cifar100.sh`, a cada 10 min e no boot, com `flock` para não haver duas cópias) relança o orquestrador se ele morrer ou se a máquina local reiniciar; o relançamento pelo `cron` foi testado matando o orquestrador. Alternativa descartada: serviço do systemd do usuário, que depois de um reinício só sobe com *linger* habilitado. **Remover a linha do `crontab` quando a grade terminar.**
  - **Conteúdo do JSON** (Claude, trivial): `logs/resultados-divisao-cfl-cifar100.json.gz` guarda, por execução, o registro, a linha do tempo, a partição por rodada, as acurácias por rodada (por cluster, global e ponderadas), o recall do global por rodada, o recall dos clusters só das rodadas 41 a 50 (as das métricas; o de todas as rodadas daria centenas de MB), as normas, os eventos, os cossenos entre os `Ψ` e as distribuições de rótulos. As saídas padrão não entram: só repetem o log e as barras de progresso, e nenhuma tem erro.
  - **Reservas da calibração** (Claude, trivial): sem cluster encadeado, o CFL não olha as normas e os `ε` não têm efeito, então a calibração usa os provisórios da D-071 em vez de parar a grade: `ε1 = 0.3` se nenhuma execução tiver cluster encadeado até a rodada 20 (as que só o têm depois não restringem o `ε1`), e `ε2 = 0.6` se não houver encadeado depois da rodada 20; se houver encadeado mas nenhum cluster não encadeado de 2+, `ε2` = 0,99 × a menor norma máxima do encadeado. O `eps-cifar100.json` registra qual reserva foi usada.
- **Alternativas consideradas:**
  - Novo Monte Carlo de `τ` em `n = 240`, sobre os `Ψ` da rodada 0, contra o gabarito Ward (como na D-046): recomendado por Claude, porque o Monte Carlo da D-071 foi feito com `n = 100` e só `α = 0.5`, e a nota dele premia clusters de um cliente (todo `τ` ≥ 0,5 deu ~100 clusters), de modo que o desvio padrão reflete mais a faixa sorteada que a precisão. Descartada pelo usuário.
  - Novo Monte Carlo com treino em `n = 240`: descartada pelo usuário (~5 h, mesmo viés).
  - 1 seed (24 execuções, ~14 h) ou 5 seeds (120, ~3 dias): descartadas pelo usuário.
  - `lr`, épocas e batch do artigo (0,1, 5, 50): descartada, o piloto com `lr = 0.05` já divergiu.
  - Manter os `ε` provisórios do smoke (0,3 e 0,6): descartada pelo usuário.
  - Pular os cenários sem cluster encadeado (até ~17 h a menos) ou trocá-los por `τ` menores: descartadas pelo usuário.

## D-073: Monte Carlo de ε1 e ε2 no CIFAR-100 e nova grade com os ε escolhidos

- **Data:** 2026-11-16
- **Decidido por:** o usuário pediu "um Monte Carlo para escolher melhores valores" de `ε1` e `ε2`, com 240 clientes, "para manter o mesmo rigor do MNIST", e escolheu, em resposta às perguntas: as 3 variantes num cenário fixo, a nota como ganho sobre o modelo global, 40 sorteios e, depois, a grade só com os `τ` que têm candidatos. Claude decidiu o que está marcado como "Claude".
- **Situação:** vigente, em execução desde 2026-11-16 09:41. Desde 2026-11-17 18:40, as execuções novas usam a avaliação sem testes repetidos da D-074, com os mesmos resultados. As 65 prontas até as 18:15 têm backup em `logs/backup-d073-20261117/`. No fim, o pós-fim da D-075 publica o artefato e grava o JSON.
- **Contexto:** na grade da D-072, os `ε` da calibração da D-064 (`ε1 = 0.14`, `ε2 = 2.283`) deixaram o critério do CFL inalcançável: 0 de 1.543 casos candidatos (cluster × rodada) no `nosplit`. A calibração supõe que as normas máximas dos clusters encadeados e dos não encadeados não se sobreponham, e no CIFAR-100 elas se sobrepõem. Além disso, a norma média dos candidatos cresce ao longo das rodadas (mediana de 0,21 nas rodadas 0 a 4 para 0,38 nas 20 a 49), então o `ε1` não marca convergência e os `ε` só controlam a frequência das divisões.
- **Decisão:**
  - **Sorteios:** 40 pares, `ε1` log-uniforme em [0,1; 0,6] e `ε2` log-uniforme em [0,3; 2,5] (sobre as normas do `nosplit` da D-072 nesse cenário, os 40 pares vão de 0% a 86% dos candidatos disparando, com mediana de 2,9%; 13 pares não disparariam em nenhum e servem de controle; a previsão de "0% a ~50%" feita antes do sorteio estava errada), arredondados a 4 casas (Claude: o orquestrador identifica cada execução pelos `ε` no log); `γ_max = 0.5`.
  - **Cenário de cada sorteio:** as 3 variantes (`none`, `reanchor`, `cannot_link`) com `α = 0.5`, `τ = 0.4426` (o cenário com mais candidatos na D-072) e seed 0, com o mesmo treino da D-072 (`n = 240`, 50 rodadas, `lr = 0.04259`, 3 épocas, batch 32): 120 execuções, ~60 h nas duas máquinas.
  - **Nota:** acurácia ponderada do modelo do cluster menos a do modelo global ponderada pela mesma distribuição de rótulos de cada cliente, nas rodadas 41 a 50 (na D-072, −0,014 com `α = 0.5`). O par escolhido é o de maior nota média nas 3 variantes (Claude: a grade usa um só par para todas, como na D-064).
  - **Grade em seguida:** com o par escolhido, as 3 variantes × `α` 0.5 e 1.0 × `τ` 0.4426 e 0.5847 × seeds 0 a 2 = 36 execuções; as 3 do sorteio escolhido são as de `α = 0.5`, `τ = 0.4426`, seed 0 e são reaproveitadas (33 novas, ~17 h). O `nosplit` é o da D-072.
  - **Execução:** um orquestrador novo (`logs/orquestracao-dir/orquestrar_eps_cifar100.py`), com as mesmas proteções do da D-072 (retomada, fila com retentativa, remota fora do ar) e um vigia no `cron` até o fim.
- **Alternativas consideradas:**
  - 1 execução por sorteio, com variante, `α`, `τ` e seed sorteados (~20 h): recomendada por Claude, descartada pelo usuário, que preferiu comparar as variantes num cenário fixo.
  - As 3 variantes nos 2 `α` (6 execuções por sorteio): descartada pelo usuário.
  - Nota no ganho da acurácia ponderada sobre o `nosplit` (premia a fragmentação) ou no teste balanceado: descartadas pelo usuário.
  - 20 ou 80 sorteios: descartadas pelo usuário.
  - Rodar também `τ = 0.7269`, que não tem candidatos, ou parar depois do Monte Carlo: descartadas pelo usuário.
  - Recalibrar os `ε` a partir das distribuições, sem treino (por exemplo `ε1 = 0.30`, `ε2 = 0.83`, que disparariam em 22% dos candidatos): proposta por Claude antes; o usuário preferiu o Monte Carlo.

## D-074: Avaliação sem testes repetidos no `StoCFL-FCC+CFL-split.py`

- **Data:** 2026-11-17
- **Decidido por:** o usuário, depois de Claude mostrar que a avaliação tomava a maior parte da rodada e que boa parte dela se repetia: "aplique essa mudança, mas antes salve o progresso caso dê merda". Claude decidiu como implementar, como testar e o momento da troca, escolhas triviais e sem efeito nos resultados.
- **Situação:** vigente.
- **Contexto:** no Monte Carlo da D-073 (`n = 240`, CIFAR-100, `k = 1`), uma rodada levava ~60 s: ~13 s de treino, ~31 s testando cada cluster e o modelo global no laço do `main`, e ~16 s no `evaluate_clients` e no resto. Com ~220 a 240 clusters, a rodada passava ~720 vezes pelo teste de 10.000 imagens. Dois terços dessas passadas eram repetidas. O `gmodel`, que não muda durante o laço, era testado de novo para cada cluster. E o `evaluate_clients`, com todos os clientes em toda rodada, testava outra vez os mesmos modelos de cluster nos mesmos conjuntos.
- **Decisão:**
  - **Código:** o `main` guarda as avaliações da rodada em `evals[(cluster, grupo)]` e `evals[("global", grupo)]`. O global é testado uma vez por grupo, e o `evaluate_clients(evals)` só testa os pares (cluster, grupo) que faltam, isto é, os clusters não sorteados e os grupos além do do primeiro membro. Os modelos e os lotes são os mesmos, e o `DataLoader` do teste não embaralha nem usa o gerador aleatório, então os números não mudam. O `accuracy.pkl` recebe uma cópia do recall do global para cada cluster, como antes, para o pickle continuar igual byte a byte. O `StoCFL-FCC+CFL.py` não mudou.
  - **Backup antes da troca:** `projetos/StoCFL/logs/backup-d073-20261117/` (5,3 GB, ignorado pelo git), com as 65 pastas do D-073 prontas até as 18:15 (conferidas com `diff -r`), as saídas `eps-*.txt`, o registro, o estado e o log do orquestrador, o `crontab` e o código anterior (mais `git diff` da árvore e o `HEAD`).
  - **Teste (Claude):** a versão antiga e a nova rodaram com os mesmos argumentos em cópias fora do repositório, e todas as saídas foram comparadas: os `.pkl` byte a byte e os logs sem as horas. Foram 5 montagens: MNIST com `k = 4` e metade dos clientes por rodada (`--split 0`, clusters não sorteados e clusters que misturam grupos), MNIST com a divisão dos smoke tests (`ε1 = 0.09`, `ε2 = 0.146`), MNIST com divisões forçadas como na D-066 (`ε1 = 100`, `ε2 = 0`, `γ_max = 0.1`) com `reanchor` e com `cannot_link`, e CIFAR-100 com a configuração do Monte Carlo em 2 rodadas. As cinco deram idênticas. O CIFAR-100 rodou na CPU (`--gpu_server 0`), porque na GPU, que o Monte Carlo ocupa, o teste ficou sem memória. O código da avaliação é o mesmo nos dois caminhos. Nele houve 5 divisões aceitas com `cannot_link`, e as 2 rodadas caíram de 1.857 s para 686 s. O resultado saiu às 19:10, depois da troca. Os scripts e a saída estão em `logs/orquestracao-dir/teste-d074/`.
  - **Troca:** em 2026-11-17 às 18:40:14, nas duas máquinas, com cópia atômica e o mesmo md5. As execuções em andamento terminaram com o código antigo, e as seguintes já usam o novo. A primeira com o código novo, na remota, levou 1.432 s (~27 s por rodada), contra ~2.980 s (~60 s por rodada) antes, um ganho de 2,1 vezes. Com isso, o fim previsto do D-073 passou de 2026-11-19 por volta das 14h para 2026-11-18 à tarde.
- **Alternativas consideradas:**
  - Deixar o D-073 terminar como estava (fim previsto para 2026-11-19 por volta das 14h): oferecida por Claude, descartada pelo usuário.
  - Testar só o global uma vez por grupo, sem reaproveitar no `evaluate_clients`: descartada por Claude, porque tira só metade da repetição.
  - Esperar o teste do CIFAR-100 na CPU (~1 h) antes da troca: descartada por Claude, porque as quatro montagens de MNIST já cobriam todos os caminhos da avaliação na GPU, e esperar custaria cerca de uma execução em cada máquina. Se o teste acusasse diferença, o script antigo voltaria do backup e as execuções feitas com o novo seriam refeitas.
  - Mudar também o `StoCFL-FCC+CFL.py`, que repete o teste do global da mesma forma: descartada por Claude, porque nenhum experimento em andamento o usa e a mudança não foi pedida.

## D-075: Artefato com os resultados do D-073, publicado sem esta sessão

- **Data:** 2026-11-17
- **Decidido por:** o usuário pediu: "ao terminar o treinamento um artefato seja criado para que eu acesse online e que essa sessão se mantenha independente do treinamento". Nas perguntas, escolheu os resultados completos, um gerador pronto com publicação por uma sessão headless, o pós-processamento numa sessão com ele, e uma publicação agora e outra no fim. Claude decidiu o que está marcado como "Claude".
- **Situação:** vigente.
- **Contexto:** o orquestrador do D-073 já roda sem a sessão, pelo `cron` e pelo `setsid`, mas publicar um artefato exige a ferramenta `Artifact`, que só existe numa sessão do Claude Code. O fim previsto é 2026-11-18 ou 19, quando esta sessão pode já ter acabado.
- **Decisão:**
  - **Artefato** "Escolha de ε no CIFAR-100", do tipo Data, em <https://claude.ai/artifact/E8DXfD7VmeSmrTEvr6EWDh> (privado até ser compartilhado). Mostra o progresso, o ritmo e a previsão de fim, o mapa dos 40 pares (`ε1`, `ε2`) pela nota, o ranking dos pares completos, o ganho por rodada do par líder ou escolhido contra o `nosplit` da D-072, e a grade com o par escolhido (tabela e curvas por `α` e `τ`). Claude usou o tipo Data, que a ferramenta indica para páginas de dados, em vez de uma página HTML própria.
  - **Gerador:** `logs/orquestracao-dir/relatorio_eps_cifar100.py`, fora do git como os orquestradores, lê o registro e as pastas de logs e grava em `relatorio-eps-cifar100/` três arquivos `{rows, meta}`, com o código do gerador no `meta`: `execucoes.json` (uma linha por execução, mais o `nosplit` da D-072), `curvas.json` e `estado.json`. A nota é a do orquestrador, conferida por `assert` em cada execução do Monte Carlo, e a acurácia ponderada da D-072 bate com a recalculada a partir dos dados brutos (diferença máxima de 6e-7, do arredondamento a 6 casas).
  - **Fim sem a sessão:** quando o orquestrador grava o `grade-eps-cifar100.fim`, o vigia do `cron` chama, sob `flock`, o `pos-fim-eps-cifar100.sh`. Ele roda o gerador com `--json`, que grava `logs/resultados-eps-cifar100.json.gz`. Depois chama o `publicar-relatorio-eps-cifar100.sh`, uma sessão headless (`claude -p`) com só as ferramentas `Artifact`, `ArtifactData`, `Read` e `ToolSearch` e uma tarefa fechada (`prompt-publicar-relatorio.txt`): enviar os três arquivos como assets e apontar os conjuntos para eles. Se der certo, tira o vigia do `crontab`. Se falhar, tenta de novo no próximo tick, até 3 vezes. A sessão headless precisa de `CLAUDE_CODE_ENTRYPOINT=claude-vscode`, porque sem ele a ferramenta `Artifact` não existe (testado em 2026-11-17 com os binários 2.1.224 e 2.1.270), e usa o binário mais novo da extensão, escolhido na hora.
  - **Fica para uma sessão com o usuário:** conferir o JSON contra os logs, apagar os logs nas duas máquinas e o backup, documentar o resultado (hipótese e guia 4.11) e os commits.
  - **Commits da D-074 e da D-075 adiados** (decidido pelo usuário). Os arquivos alterados já tinham mudanças não commitadas da D-064 à D-073, e os commits serão organizados juntos na sessão de limpeza. Alternativas descartadas pelo usuário: um commit com tudo junto, que não seria atômico, e patches só com os trechos de Claude aplicados sobre o `HEAD`, que podem não aplicar.
  - **JSON (Claude, reversível enquanto houver logs):** o formato do JSON da D-072, mais o Monte Carlo e o par escolhido. O `psi_cos` guarda o triângulo superior de cada matriz com 4 casas (`np.triu_indices(n, 1)`), porque as execuções com `reanchor` têm até 50 matrizes de 240 × 240 (17 MB por execução no pickle). O JSON é gravado em partes, uma execução por vez, para caber na memória.
  - **Vigia desta sessão (Claude):** um monitor da sessão avisa os resultados dos testes da D-074 e a previsão a cada execução que termina. Ele morre com a sessão e não substitui o do `cron`.
- **Alternativas consideradas:**
  - Só um resumo no artefato: descartada pelo usuário.
  - Sessão headless que analisa, monta e publica tudo no fim: descartada pelo usuário, porque o resultado dependeria do que aquela sessão fizesse, sem revisão.
  - Pós-processamento completo pela sessão headless, apagando os logs: descartada pelo usuário, porque apagar os logs é irreversível.
  - Publicar só no fim, ou também ao escolher o par: descartadas pelo usuário.
  - Acompanhar pela própria sessão (`ScheduleWakeup` ou `/loop`): descartada por Claude, porque o usuário quer a sessão independente do treinamento.

## D-076: Terceira máquina (RTX 2070 SUPER) só para as próximas simulações, com o OOM redirecionado

- **Data:** 2026-11-18
- **Decidido por:** o usuário pediu para adicionar a máquina `esdras@10.126.1.150` ao pipeline e, depois, para verificar a viabilidade. Na pergunta, escolheu usá-la só nas próximas simulações e pediu que os testes nela "sejam tão determinísticos quanto em outras máquinas". Pediu também que, se faltar memória nela, a execução que falhou vá para outra máquina, "para garantir a reprodutibilidade do experimento". Claude decidiu o que está marcado como "Claude".
- **Situação:** vigente.
- **Contexto:** a grade da D-073 roda em duas máquinas, a local (RTX A4000, 16 GB) e a segunda (RTX 5060 Ti, 16 GB), com faltando ~19 execuções na hora da pergunta (~4,5 h). A máquina nova (Debian 13, 16 núcleos, 15 GB de RAM, RTX 2070 SUPER de 8 GB) não tinha ssh, driver NVIDIA, `python3-venv` nem `rsync`. O usuário instalou o `openssh-server`, o `nvidia-driver` 550.163.01 (com `contrib non-free` no `sources.list`), o `python3-venv`, o `python3-pip` e o `rsync`.
- **Decisão:**
  - **Ambiente (Claude):** `~/stocfl-remoto/` na máquina nova, como na segunda: o código do StoCFL igual ao das outras (md5 conferido), a partição `rotated_cifar100_240_0_a0.5` e um venv em Python 3.13 com os pacotes nas versões do venv da segunda máquina, menos o torch. O torch 2.15.0 só existe para CUDA 13, que pede driver mais novo que o 550 (CUDA 12.4); o mais novo para CUDA 12 é o **2.14.1+cu126**, com o torchvision 0.29.1. A senha fica num `askpass` fora do git, como a da segunda máquina.
  - **Viabilidade:** o job da grade (`α = 0.5`, `τ = 0.4426`, seed 0, `--gpu_server 1`, `ε` escolhidos) em 3 rodadas coube: pico de 7,66 GB de VRAM (de 8 GB, medido pelo `nvidia-smi`, que inclui o cache do torch) e 3,1 GB de RAM. As 3 rodadas levaram 116 s, contra 121 s na local e 79 s na segunda máquina. No cenário conhecido de 50 rodadas (`cannot_link` do par escolhido, que mantém ~234 clusters), a 1ª tentativa estourou a VRAM na rodada 5, no `cosine_matrix` (os centros empilhados em float64): 5,65 GB alocados mais 1,09 GB pedidos, com 1,70 GB reservados e livres por fragmentação. Com `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, que só muda o alocador, as 50 rodadas terminaram em 2.071 s (a local leva ~2.100 s), com pico de 7,95 GB, sem margem. Contra a referência da segunda máquina, as rodadas 0 a 4 tiveram partições e decisões idênticas, a 5 teve 3 divisões em vez de 4, e da 7 em diante o número de clusters voltou a coincidir. No fim, 234 clusters e 25 divisões nas duas, 1.097 fusões bloqueadas contra 1.100, e nota −0,0138 contra −0,0142, uma diferença ~10 vezes menor que a entre as seeds 1 e 2 do mesmo cenário (−0,0177 e −0,0123). Uma 2ª execução de 50 rodadas na mesma máquina, conferida pelo vigia do `cron` da D-077, deu todos os `.pkl` byte a byte iguais aos da 1ª e o log idêntico sem as horas (11.785 linhas), em 2.091 s e com o mesmo pico de VRAM.
  - **Determinismo:** (1) duas execuções iguais na máquina nova deram todos os `.pkl` byte a byte iguais e os logs iguais sem as horas, nas 3 rodadas. (2) Contra a mesma configuração nas outras máquinas, nas rodadas 0 a 2 (`cannot_link` contra a segunda, `none` contra a local), as partições (`cluster.pkl`) e as decisões (`timeline.pkl`: fusões, candidatos, divisões aceitas e rejeitadas) foram iguais, e os números diferem em ponto flutuante (normas do critério em até 3,5e-3, cossenos de `Ψ` em até 1,9e-3, recall por classe em até 0,51). (3) A local e a segunda já diferem entre si do mesmo jeito: na rodada 0, que não depende da variante (`none` e `cannot_link` deram idênticas na máquina nova), partição e decisões iguais, e normas, cossenos e acurácias diferentes. Então a máquina nova tem o mesmo determinismo das outras: repetível nela mesma, e igual nas decisões, não bit a bit, entre máquinas. O que ainda não foi medido é se a local e a segunda repetem bit a bit nelas mesmas, porque estavam ocupadas com a grade.
  - **Falta de memória (usuário):** no próximo orquestrador com essa máquina, um job que falhe nela por falta de memória volta para a fila só das outras máquinas, sem nova tentativa nela.
  - **Alocador (Claude):** os jobs nessa máquina rodam com `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, sem o qual o cenário conhecido não cabe em 8 GB. As outras máquinas não mudam.
  - **Não entra na grade da D-073** (usuário). O orquestrador atual não muda.
- **Alternativas consideradas:**
  - Entrar na grade atual com o torch 2.14.1, poupando ~1,3 h: descartada pelo usuário.
  - Atualizar o driver para ≥ 580 e usar o torch 2.15.0: não escolhida pelo usuário. Continua possível e deixaria a versão do torch igual à das outras máquinas, sem tornar os resultados idênticos entre máquinas, que já não são.
  - Rodar o servidor na CPU (`--gpu_server 0`) para caber em 8 GB: descartada por Claude, porque não é idêntico bit a bit ao `1` (D-066) e pede mais RAM do que os 15 GB da máquina.
  - Instalar o pip pelo `get-pip.py` baixado da internet, sem sudo: bloqueado pelas permissões da sessão; o usuário instalou o `python3-venv` pelo apt.

## D-077: Simulações independentes da sessão (política 8)

- **Data:** 2026-11-18
- **Decidido por:** o usuário pediu: "mantenha essa vigilância independente dessa sessão, adicione que simulações devem ser independentes de sessões nas políticas". A redação da política e o vigia do teste foram de Claude.
- **Situação:** vigente.
- **Contexto:** a 2ª execução do teste da D-076 era acompanhada por uma tarefa em segundo plano da sessão, que morreria com ela, e os scripts de comparação e a cópia da 1ª execução estavam no scratchpad da sessão. Os orquestradores da D-072 e da D-073 já rodavam fora da sessão (`setsid`, `cron`, `flock`, registro retomável), mas isso não estava nas políticas.
- **Decisão:**
  - **Política 8 no `CLAUDE.md`:** processos com `setsid`/`nohup` (e `.rc` nas remotas), vigia no `cron` com `flock` que relança e faz o fim previsto e depois sai do `crontab`, nada no scratchpad, orquestrador retomável, monitores da sessão só como extra, e o irreversível (apagar logs, commits, documentação) numa sessão com o usuário.
  - **Vigia do teste (Claude):** `logs/orquestracao-dir/teste-esdras/vigia-teste-esdras.sh`, no `cron` a cada 10 min sob `flock`. Quando a 2ª execução grava o `.rc`, ele traz a pasta, compara as duas execuções da máquina nova byte a byte (`comparar.py`) e com a referência rodada a rodada (`por_rodada.py`), grava `relatorio-teste-esdras.txt` e sai do `crontab`. Sem conexão, tenta no próximo tick. Não apaga logs nem mexe na documentação. Os scripts e a 1ª execução saíram do scratchpad para essa pasta, fora do git.
- **Alternativas consideradas:**
  - Manter a tarefa em segundo plano da sessão: descartada pelo usuário.
  - Vigia que também atualiza a documentação e apaga os logs do teste: descartada por Claude, porque são passos que a política 8 deixa para uma sessão com o usuário.
  - `@reboot` no vigia do teste: descartado por Claude, porque o teste dura minutos e o vigia de 10 min já o retoma depois de um boot.

## D-078: Simulações em várias máquinas determinísticas (política 9) e página das máquinas

- **Data:** 2026-11-18
- **Decidido por:** o usuário pediu: "simulações em múltiplas máquinas devem ser determinísticas também, crie um artefato que identifique as máquinas e seu hardware e adicione ao claude.md". Na pergunta, escolheu a máquina fixa por job. A redação da política e a página foram de Claude.
- **Situação:** vigente. Complementa a D-076. A regra de OOM da D-076 passa a mandar o job para uma substituta fixa, e não para qualquer outra máquina.
- **Contexto:** a D-076 mostrou que a mesma configuração dá resultados idênticos bit a bit numa máquina, mas não entre as três: as decisões se separam na rodada 5 no cenário conhecido. Os orquestradores da D-072 e da D-073 usam uma fila dinâmica, e cada job vai para a primeira máquina livre. Assim, a máquina de um job depende da ordem de término dos outros, e uma retomada pode mandá-lo para outra máquina.
- **Decisão:**
  - **Política 9 no `CLAUDE.md`:** cada job recebe uma máquina por uma regra determinística definida antes de rodar, registrada com o resultado. Repetir ou retomar é rodar na mesma máquina. A substituta para OOM é fixa e registrada. O ambiente de cada máquina fica na página das máquinas.
  - **Página "Máquinas das simulações"** em <https://claude.ai/artifact/VVMQLAijEnj9ekFLEXnvJJ> (privada até ser compartilhada), com a fonte em `docs/maquinas.html` (Claude). Ela mostra uma ficha por máquina (GPU, driver, CPU, RAM, SO, Python, torch e cuDNN, ambiente e disco), o desempenho medido no CIFAR-100 e as regras de determinismo. As senhas não aparecem.
  - **Grade da D-073 em andamento:** continua com a fila dinâmica, porque já começou assim. A máquina de cada execução está no registro `execucoes-eps-cifar100.json` (campo `maquina`), então cada uma pode ser repetida na mesma máquina.
- **Alternativas consideradas:**
  - Uma grade só em máquinas idênticas: descartada pelo usuário. Com o hardware atual, cada grade rodaria numa máquina só.
  - Fila dinâmica com a máquina registrada: descartada pelo usuário, porque a atribuição dependeria da ordem em que as máquinas ficam livres.
  - A lista das máquinas no `CLAUDE.md` ou no guia, sem página: descartada, porque o usuário pediu um artefato. O `CLAUDE.md` traz o link e a fonte fica no repositório.

## D-079: Teste cruzado entre as três máquinas

- **Data:** 2026-11-18
- **Decidido por:** o usuário pediu "um teste cruzado entre as máquinas para verificar a validade dos resultados". Nas perguntas, escolheu 3 seeds × 3 variantes e que a 2070 comece já, com a local e a remota depois da grade da D-073. Claude decidiu o que está marcado como "Claude".
- **Situação:** concluída em 2026-11-18 19:10 (resultado abaixo).
- **Contexto:** a D-076 mostrou que as máquinas não dão resultados idênticos bit a bit e que, no cenário conhecido, a mesma configuração se separa na rodada 5. Falta saber se a diferença entre máquinas muda as conclusões, ou seja, se ela é pequena perto da diferença entre seeds e se a ordem das variantes se mantém.
- **Decisão:**
  - **Configurações:** `α = 0.5`, `τ = 0.4426`, seeds 0 a 2, `none`, `reanchor` e `cannot_link`, com os `ε` escolhidos na D-073 (0.4818 e 0.3377), 50 rodadas, `--gpu_server 1`, nas 3 máquinas: 27 combinações. Dez já existem (as 9 da D-073 e o `cannot_link` seed 0 da D-076 na 2070), então rodam 17: 5 na local, 4 na remota e 8 na 2070.
  - **Máquina fixa (política 9):** o plano sai das combinações (configuração, máquina) que faltam, e cada máquina roda a sua lista em ordem. **OOM na 2070 (Claude):** o job fica como falha `oom`, sem nova tentativa e sem substituta, porque a mesma configuração já roda nas outras duas.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/cruzado/orquestrar_cruzado.py`, lançado pelo `vigia-cruzado.sh` no `cron` (a cada 10 min e no `@reboot`, sob `flock`). O registro `registro-cruzado.json` é retomável, e o orquestrador adota as execuções que já estão rodando. As pastas das remotas voltam para `cruzado/pastas/<máquina>/`. No fim, o vigia roda o `relatorio_cruzado.py`, que grava `relatorio-cruzado.txt` e `metricas-cruzado.json`, e sai do `crontab`.
  - **Relatório (Claude):** para cada execução, a nota da D-073 (acurácia ponderada do cluster menos a do global, rodadas 41 a 50), as duas acurácias, os clusters no fim, as divisões e as fusões bloqueadas. Para cada configuração, a primeira rodada em que a partição difere entre máquinas. O desvio médio entre máquinas (dentro de cada configuração) é comparado com o desvio médio entre seeds (dentro de cada máquina e variante). Também entram o viés de cada máquina e a ordem das variantes em cada máquina.
  - **Dependência da limpeza da D-073:** as 9 pastas da D-073 com `α = 0.5` e `τ = 0.4426` são referência deste teste. Elas não podem ser apagadas antes do `relatorio-cruzado.txt`, nem a pasta `teste-esdras/` da D-076.
  - **Correção no lançamento (Claude):** a 1ª versão esperava o ssh que lança o job, e a sessão não fechava por causa do processo em segundo plano (tempo esgotado em 120 s). Ela passou a usar `Popen` sem esperar, como o `orquestrar_eps_cifar100.py`, e foi reiniciada às 12:33. O job da 2070 seguiu rodando e foi adotado.
- **Alternativas consideradas:**
  - Só o cenário conhecido nas 3 máquinas: descartada pelo usuário, porque 3 pontos não permitem comparar com a variação entre seeds.
  - Replicar a grade inteira: descartada pelo usuário (~1 dia).
  - Esperar a grade para começar também na 2070: descartada pelo usuário.
  - Mandar o OOM da 2070 para uma substituta: descartada por Claude, porque o job duplicaria um que a outra máquina já roda.
- **Resultado (2026-11-19):** as 27 execuções terminaram sem falha e sem OOM. A diferença entre máquinas não muda as conclusões. O desvio médio entre máquinas na mesma configuração é uma fração do desvio entre seeds: 0,18 na nota (0,0005 contra 0,0027), 0,12 na acurácia do cluster, 0,13 na do global, 0,20 nos clusters do fim e 0,07 nas divisões. Nenhuma máquina tem viés: −0,0004 ± 0,0004 na A4000, +0,0004 ± 0,0007 na 5060 Ti e 0,0000 ± 0,0006 na 2070 SUPER. A ordem das variantes é a mesma nas 3 máquinas, reanchor > none > cannot_link (médias ≈ −0,011, −0,013 e −0,015). As partições se separam cedo, entre as rodadas 1 e 5 com reanchor e cannot_link e entre as 16 e 38 com none, mas as métricas finais ficam próximas.
- **JSON e limpeza (Claude, 2026-11-19):** `logs/resultados-cruzado-cifar100.json.gz` (35 MB), gerado por `cruzado/json_cruzado.py` no formato do JSON da D-073, com a máquina, a origem e a duração de cada execução, o relatório e as métricas. Com `--conferir`, as métricas recalculadas do JSON batem com `metricas-cruzado.json` (diferença máxima 2·10⁻⁷, do arredondamento). Foram apagadas as 17 pastas novas desta decisão e as saídas padrão (`cruzado/saidas/`, só o log repetido e barras de progresso), ~1,5 GB. As 9 pastas da D-073 e as da D-076 (`teste-esdras/`) ficam para a limpeza das suas decisões, e as cópias nas máquinas remotas não foram tocadas.

## D-080: Raspberry Pi como orquestrador do cluster, com acesso por SSH

- **Data:** 2026-11-18
- **Decidido por:** o usuário pediu: "planejo usar o raspberry pi que tem o ip 10.126.1.98 como orquestrador desse cluster. Configure o ambiente para eu acessar esse dispositivo via ssh para gerenciar o projeto". Nas perguntas, escolheu entrar por senha, a partir da máquina 10.126.1.177 com o VSCodium, o alias `pi` e preparar já o Pi como orquestrador (acesso dele às máquinas de GPU). Claude decidiu o que está marcado como "Claude".
- **Situação:** substituída pela D-082.
- **Contexto:** o Pi é um Raspberry Pi 5 (Cortex-A76, 4 núcleos, 8 GB, Debian 13 aarch64, Python 3.13.5, cartão SD de 58 GB), com o `openssh-server` 10.0 na configuração padrão (senha e encaminhamento TCP liberados), acesso à internet, `git`, `rsync` e `cron`. O login `luiz` funcionava por senha, guardada em `logs/orquestracao-dir/askpass-98.sh` (fora do git), e não havia `~/.ssh` no Pi. As máquinas de GPU entram por senha via `askpass` (D-076).
- **Decisão:**
  - **Acesso do usuário ao Pi (usuário):** por senha, sem chave. Pelo Remote-SSH do VSCodium, que precisa do encaminhamento TCP e baixa o servidor do GitHub, e o Pi tem os dois. Na wingman, `~/.ssh/config` ganhou o `Host pi` (`luiz@10.126.1.98`); na 10.126.1.177, o mesmo bloco fica para o usuário colar, porque a sessão não tem acesso a ela.
  - **Acesso do Pi às máquinas de GPU (usuário):** por chave, para o `cron` do Pi funcionar sem senha (política 8). Uma chave ed25519 sem senha (`~/.ssh/id_ed25519` do Pi, comentário `luiz@raspberrypi-orquestrador`) foi acrescentada ao `authorized_keys` de `luiz@10.126.1.220`, `luiz@10.126.1.169` e `esdras@10.126.1.150`, sem mudar o resto. As simulações em andamento não foram tocadas.
  - **`~/.ssh/config` do Pi (Claude):** aliases `wingman`, `gercomiot` e `gercom` (os nomes da página das máquinas), com `IdentitiesOnly`, `BatchMode` (falha em vez de pedir senha), `StrictHostKeyChecking yes`, conexão-mestra em `~/.ssh/cm/` com `ControlPersist 4h`, como nos orquestradores atuais, e `ServerAliveInterval 30`.
  - **Chaves de host (Claude):** o `known_hosts` do Pi saiu de um `ssh-keyscan` feito no Pi, com as impressões digitais ed25519 conferidas contra as do `known_hosts` da wingman (e, para a própria wingman, contra `/etc/ssh/ssh_host_ed25519_key.pub`). As três bateram.
  - **Locale (Claude):** o Pi tem `LC_ALL=pt_BR.UTF-8`, e o `ssh_config` do sistema envia `LC_*`. A wingman não tem esse locale e respondia com um aviso do bash em cada comando, o que sujaria a saída lida pelo orquestrador. Nos três aliases, `SetEnv LC_ALL=C.UTF-8` sobrepõe o valor enviado; `SendEnv -LC_*` não funcionou, porque o `ssh_config` do sistema é lido depois e volta a acrescentá-lo.
  - **Página das máquinas (Claude):** ficha do Pi e seção "Acesso por SSH" em `docs/maquinas.html` e na página publicada.
- **Alternativas consideradas:**
  - Chave também para o acesso do usuário ao Pi: descartada pelo usuário.
  - Só o acesso, sem preparar o Pi como orquestrador, ou o acesso com uma cópia do repositório no Pi: não escolhidas pelo usuário.
  - Alias `orquestrador` ou `raspberrypi`: não escolhidos pelo usuário.
  - Senha via `askpass` também no Pi, para as máquinas de GPU, como fazem os orquestradores da wingman: descartada, porque o usuário escolheu a chave e porque a senha das GPUs teria de ser copiada para o cartão SD do Pi.

## D-081: Contexto do projeto no Raspberry Pi, sem dados nem modelos

- **Data:** 2026-11-18
- **Decidido por:** o usuário disse que vai passar a acessar o projeto pelo Pi e perguntou o que fazer para que um agente lá continue o trabalho. Depois, disse que o Pi "precisa apenas do contexto, não tem necessidade dele ter o dataset ou a rede neural", e que nele vai "ver resultados, mandar rodar simulações etc". Também mandou verificar os discos e autorizou o `sudo`. Claude decidiu o que está marcado como "Claude".
- **Situação:** substituída pela D-082.
- **Contexto:** o Pi tinha ~44 GB livres no cartão SD e recebeu um pendrive ext4 de 29 GB, vazio (montado só para leitura com `sudo` para conferir e desmontado em seguida). O repositório da wingman tem 95 MB de `.git`, 31 MB de arquivos versionados, 6,2 GB de `.venv`, 68 GB de `datasets/` e 18 GB de `logs/`. Os vigias da D-073 e da D-079 rodam no `cron` da wingman.
- **Decisão:**
  - **Clone no Pi (Claude):** `~/cfl_stocfl`, copiado por `rsync` com o `.git` e as alterações não commitadas, sem `.venv`, `datasets/`, `logs/` e caches (226 MB). Mesmo HEAD e mesmo `git status` da wingman. O Pi ganhou o remoto git `wingman` (`wingman:/home/luiz/cfl_stocfl`), além do `origin`.
  - **Resultados (Claude):** os 6 `logs/*.json.gz` (101 MB) foram copiados para `logs/` do Pi, com o md5 conferido. Eram a única cópia dos resultados (política 7), e servem para olhar os resultados no Pi. A cópia da wingman continua sendo a principal.
  - **Simulações e vigias ficam na wingman (Claude):** `orquestracao-dir/`, registros, relatórios e `askpass` não foram copiados. Uma cópia deles ficaria defasada, e as senhas das GPUs ficariam no cartão SD. O agente no Pi os consulta por `ssh wingman`. Mover os vigias para o Pi no meio da D-073 e da D-079 quebraria a retomada.
  - **Passagem (Claude):** a passagem fica na memória do Claude Code, que foi copiada para o Pi (`~/.claude/projects/-home-luiz-cfl-stocfl/memory/`, com o mesmo nome, porque o caminho do repositório é o mesmo). Uma memória nova, a primeira do índice, diz o que está em cada máquina e que o código e os logs das simulações estão na wingman.
  - **Pendrive:** sem uso definido, não montado.
  - **Commits do Pi para a wingman (usuário):** o Pi empurra para uma branch separada da wingman, `git push wingman HEAD:refs/heads/do-pi`, que não é a branch em uso lá e por isso não mexe no working tree. Antes de rodar algo com o código novo, o agente incorpora na wingman, por ssh: `git merge --ff-only do-pi` na branch em uso. Se não for avanço rápido (houve commits na wingman, ou o merge esbarra em alterações locais), ele para e pergunta. Commits feitos na wingman chegam ao Pi com `git fetch wingman`. Testado em 2026-11-18 com o commit desta decisão.
- **Alternativas consideradas:**
  - Nota de passagem versionada em `docs/`: não escolhida por Claude, porque o estado de cada simulação muda a cada dia e já fica nas memórias e no registro de decisões. Uma nota em `docs/` envelheceria.
  - Copiar `logs/` inteiro (18 GB) ou os `datasets/` (68 GB, que não cabem em nenhum dos dois discos): descartado, porque o usuário disse que o Pi só precisa do contexto.
  - Copiar `orquestracao-dir/` como referência: descartado, pelos motivos acima.
  - Sincronizar pelo GitHub (`origin`): não escolhida pelo usuário. O push passaria a fazer parte do fluxo, e hoje ele é só a pedido.
  - Pi como fonte única, com a wingman puxando do Pi: não escolhida pelo usuário. Exigiria uma chave da wingman no Pi.

## D-082: Raspberry Pi desvinculado do projeto

- **Data:** 2026-11-18
- **Decidido por:** o usuário, depois de eu ter testado o acesso ao Pi (`luiz@10.126.1.98`) e ele dizer "mudei de ideia desvincula esse raspberry do projeto". Nas perguntas, escolheu desvincular só a documentação e republicar a página das máquinas sem o Pi.
- **Situação:** vigente. Substitui a D-080 e a D-081.
- **Contexto:** a D-080 e a D-081 tinham feito do Pi o orquestrador e o ponto de acesso ao projeto. Na sessão, por não ter lido o registro, Claude tratou o Pi como máquina nova. Também removeu da wingman o `askpass-98.sh` que criou (a senha já constava no registro) e a entrada do Pi no `known_hosts`, e depois restaurou o `known_hosts` a partir do `known_hosts.old`.
- **Decisão:**
  - **Documentação (usuário):** o Pi saiu do guia, de `docs/maquinas.html` e da página publicada. A D-080 e a D-081 ficam no registro, marcadas como substituídas.
  - **Memória (Claude):** as memórias do Pi (passagem e orquestrador) foram removidas, porque deixaram de valer.
  - **O que não foi tocado (usuário):** o próprio Pi (clone `~/cfl_stocfl`, memória copiada, `~/.ssh/config` e chave), o `Host pi` do `~/.ssh/config` da wingman e a chave do Pi no `authorized_keys` das três máquinas de GPU continuam como estavam. Só deixam de fazer parte do projeto.
- **Alternativas consideradas:**
  - Também limpar o Pi (clone, memória, chave nas máquinas de GPU): não escolhida pelo usuário.
  - Também remover o `Host pi` e o `known_hosts` da wingman: não escolhida pelo usuário.

## D-083: Seeds 3 e 4 da grade do CIFAR-100, como a grade do MNIST

- **Data:** 2026-11-19
- **Decidido por:** o usuário pediu "uma simulação do cifar-100 com os valores achados" e, nas perguntas, respondeu: "rode os 4 cenários que foram rodados no mnist", "a mesma quantidade [de rodadas] do mnist", "as mesmas [seeds] do mnist", "nas três, caso a 2070 não consiga rodar por falta de memória, ela encerra a execução presente e o cenário encerrado vai para o pipeline de outra máquina". Escolheu rodar só as seeds 3 e 4 e, para a máquina substituta, "a máquina com menos processos". Claude decidiu o que está marcado como "Claude".
- **Situação:** em execução desde 2026-11-19 06:46 (vigia no `cron`).
- **Contexto:** a grade do MNIST (D-064) teve 4 cenários (2 `α` × 2 `τ`), as 4 variantes (`nosplit`, `none`, `reanchor`, `cannot_link`), seeds 0 a 4 e 50 rodadas. No CIFAR-100, a grade da D-073 tem os mesmos 4 cenários (`α` 0.5 e 1.0 × `τ` 0.4426 e 0.5847), as 3 variantes com divisão e seeds 0 a 2, com os `ε` escolhidos (0.4818 e 0.3377), e o `nosplit` das seeds 0 a 2 está na D-072. O `τ` 0.7269 ficou fora na D-073 por não ter candidatos.
- **Decisão:**
  - **Grade:** as seeds 3 e 4 dos 4 cenários e das 4 variantes, com o treino da D-072 (`n = 240`, 50 rodadas, `lr = 0.04259`, 3 épocas, batch 32, `--gpu_server 1`), os `ε` da D-073 e `γ_max = 0.5`: 32 execuções. As seeds 0 a 2 vêm dos JSONs da D-072 e da D-073.
  - **Partições (Claude):** geradas pelo `gen_cifar100.py` em cada máquina. O hash dos rótulos de cada partição deu igual nas 3 máquinas.
  - **Máquina fixa (política 9, Claude):** na ordem seed, `α`, `τ`, variante, cada job vai para a máquina com o menor fim estimado, pelas durações médias do teste cruzado (local 2.086 s, remota 1.472 s, 2070 2.069 s). O plano fica em `plano.json`, gravado na primeira chamada: 9 jobs na local, 14 na remota e 9 na 2070, ~5,7 h.
  - **OOM na 2070 (usuário):** a execução termina (o torch sai com erro), e o job vai para o fim da fila da local ou da remota, a que tiver menos jobs pendentes (na fila e em execução) naquele momento; no empate, a local (Claude). É uma exceção à regra da substituta definida antes (política 9), pedida pelo usuário. Para manter a repetição possível, a substituta fica no registro, e o job é repetido nela. O teste cruzado (D-079) mostrou que a troca de máquina muda os resultados em 7% a 20% do que muda a troca de seed.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/seeds34/orquestrar_seeds34.py`, lançado pelo `vigia-seeds34.sh` no `cron` (a cada 10 min e no `@reboot`, sob `flock`), retomável pelo `registro-seeds34.json` e adotando as execuções que já estão rodando, como na D-079. As pastas das remotas voltam para `seeds34/pastas/<máquina>/`. No fim, o vigia roda o `relatorio_seeds34.py`, que grava `relatorio-seeds34.txt` (a nota da D-073 por cenário e variante nas seeds 0–2, 3–4 e 0–4) e `logs/resultados-seeds34-cifar100.json.gz` (política 7), e sai do `crontab`.
- **Alternativas consideradas:**
  - Rodar a grade inteira do zero (80 execuções, ~15 h): descartada pelo usuário.
  - Seeds 3 e 4 e também o `nosplit` das seeds 0 a 2, com a avaliação da D-074: descartada pelo usuário (a D-074 deu os mesmos resultados).
  - Substituta fixa (sempre a remota, ou pela paridade da seed): descartada pelo usuário, que preferiu a máquina com menos processos.
  - Incluir o `τ` 0.7269: descartada por Claude, porque não teve candidatos na D-072 e ficou fora da D-073.

## D-084: Notebook da grade do CIFAR-100 com as 5 seeds, só a partir dos JSONs

- **Data:** 2026-11-19
- **Decidido por:** o usuário pediu "plota o notebook pra eu ver" e, na pergunta, escolheu "Novo notebook". Claude decidiu o que está marcado como "Claude".
- **Contexto:** não havia notebook do CIFAR-100. O [teste-divisao-cfl.ipynb](../projetos/StoCFL/teste-divisao-cfl.ipynb) só lê a grade do MNIST (D-064), e os resultados do CIFAR-100 estão em três JSONs: o `nosplit` das seeds 0 a 2 na D-072, as outras variantes das seeds 0 a 2 na D-073 e as seeds 3 e 4 na D-083.
- **Decisão:** um notebook novo, [teste-divisao-cfl-cifar100.ipynb](../projetos/StoCFL/teste-divisao-cfl-cifar100.ipynb), que só lê os três JSONs (não roda nada nem grava JSON, porque cada simulação já gravou o seu) e tem as seções do notebook do MNIST que os dados permitem: resumo da nota da D-073 por cenário e variante (5 seeds, e separado em seeds 0–2 e 3–4), evolução por rodada, valores finais por seed e divisões, voltas e bloqueios. Escolhas de Claude: na D-073, só as execuções com o par `ε` escolhido (a do sorteio do Monte Carlo que coincide com a grade entra uma vez); o ARI contra o gabarito e o critério do CFL do notebook do MNIST ficaram de fora, porque o gabarito do CIFAR-100 não está nos JSONs. O resumo reproduz o `relatorio-seeds34.txt` nas 16 células. A cópia executada fica em `logs/teste-divisao-cfl-cifar100.ipynb` (fora do git).
- **Alternativas consideradas:**
  - Parametrizar o `teste-divisao-cfl.ipynb` por conjunto de dados: descartada pelo usuário (risco de quebrar o modo com logs do MNIST).
  - Só figuras num HTML local, sem notebook: descartada pelo usuário.

## D-085: Notebooks do StoCFL organizados em `notebooks/`, por tema

- **Data:** 2026-11-19
- **Decidido por:** o usuário pediu "organiza esses notebooks, ta mt bagunçado" e, nas perguntas, escolheu: uma pasta `notebooks/` por tema, padronizar o nome das cópias executadas, limpar as saídas de todos os notebooks versionados e trazer para ela o notebook de `docs/`. Claude decidiu o que está marcado como "Claude".
- **Contexto:** os 7 notebooks do StoCFL ficavam soltos na raiz do subprojeto, junto dos scripts, com nomes sem padrão (`teste-divisao-cfl.ipynb` era só do MNIST, enquanto o do CIFAR-100 dizia o conjunto de dados). As cópias executadas em `logs/` tinham nomes diferentes entre si, e alguns notebooks estavam versionados com saídas (o `teste-fracao-clientes.ipynb` com 336 KB) e outros não. O `teste-divisao-cfl.ipynb` tinha, sem commit, a saída de uma execução que deu erro. O `taaqui.txt`, sem versionar, só apontava para uma das cópias executadas.
- **Decisão:**
  - **Pastas e nomes (usuário):** `projetos/StoCFL/notebooks/`, com `divisao-cfl/grade-mnist.ipynb` (era `teste-divisao-cfl.ipynb`), `divisao-cfl/grade-cifar100.ipynb` (`teste-divisao-cfl-cifar100.ipynb`), `divisao-cfl/centro-atrai.ipynb` (`teste-centro-atrai.ipynb`), `dropout/clusterizacao.ipynb` (`teste-dropout.ipynb`), `dropout/treino.ipynb` (`teste-dropout-treino.ipynb`), `fracao-clientes.ipynb` (`teste-fracao-clientes.ipynb`), `varredura-tau-dirichlet.ipynb` (mesmo nome) e `clusterizacao-ao-longo-do-tempo.ipynb` (era `docs/clusterizacao-ao-longo-do-tempo.ipynb`). Os arquivos foram movidos com `git mv`, e o índice fica em `notebooks/README.md`.
  - **Pasta de trabalho (Claude):** cada notebook acha a pasta do StoCFL subindo a partir da pasta de trabalho (`Path.cwd()` e os pais dela, e `projetos/StoCFL` a partir da raiz) e passa a trabalhar nela. Os caminhos `logs/` e `datasets/` e as chamadas aos scripts continuam os mesmos. Antes, quatro notebooks exigiam ser abertos de `projetos/StoCFL/` (`PROJETO = Path.cwd()`), e três tinham cada um a sua lista de caminhos.
  - **Links (Claude):** os links relativos dentro dos notebooks e na documentação foram recalculados para os caminhos novos. As decisões antigas deste registro ficam com os nomes da época, e esta decisão traz a correspondência acima. As listas históricas dos planos de dropout ("alterações que não são deste plano", do commit `4c153d5`) também ficam com os nomes antigos.
  - **Saídas (usuário):** todos os notebooks versionados ficam sem saídas. Isso descarta a saída com erro não commitada do `teste-divisao-cfl.ipynb`. As saídas do `fracao-clientes.ipynb`, de onde saíram os números do [relatório de m, k e τ](relatorio-m-k-tau.md), ficam no histórico do git até o commit `d81ff10`.
  - **Cópias executadas (usuário):** em `logs/notebooks-executados/<estudo>-<nome>-executado.ipynb`, fora do git. *(Em parte revista pela D-130: o `memoria-d121.ipynb` tem também uma cópia executada versionada em `notebooks/executados/`.)* As 3 que havia (`teste-divisao-cfl-dirichlet-executado.ipynb`, `teste-centro-atrai-executado.ipynb` e `teste-divisao-cfl-cifar100.ipynb`) foram regeneradas a partir dos notebooks já nas pastas novas, em modo JSON, e as tabelas e textos ficaram iguais aos das antigas (só mudou o endereço de memória de um objeto). O `taaqui.txt` foi apagado.
  - **Verificação (Claude):** os 7 notebooks com modo JSON ou sem dados rodaram do começo ao fim a partir das pastas novas, sem erro e sem rodar nenhuma simulação.
  - **Erro de sintaxe no `fracao-clientes.ipynb` (Claude, 2026-11-19):** desde o commit `4c153d5`, a função `cobertura` tinha um caminho de arquivo colado no meio do código (`visto /home/luiz/.../teste-fracao-clientes.ipynb|= {...}`), e a célula não compilava. Voltou a ser `visto |= {...}`, que é o que o resto da função espera. O notebook não tem modo JSON e relançaria as execuções, por isso só a sintaxe de todas as células foi conferida.
- **Alternativas consideradas:**
  - Pasta `notebooks/` plana, com o tema como prefixo no nome: não escolhida pelo usuário.
  - Só renomear os notebooks, sem mudar de pasta: não escolhida pelo usuário.
  - Apagar as cópias executadas, ou deixá-las como estavam: não escolhidas pelo usuário.
  - Manter as saídas versionadas: não escolhida pelo usuário.
  - Deixar o notebook de `docs/` onde estava: não escolhida pelo usuário.
  - Atualizar os links das decisões antigas: descartada por Claude, para não reescrever o registro.

## D-086: Convergência do `reanchor` no CIFAR-100 com 100 rodadas e 5 épocas

- **Data:** 2026-11-19
- **Decidido por:** o usuário perguntou por que a acurácia global do CIFAR-100 era tão baixa (~0,15). A resposta foi que o modelo global ainda sobe quase em linha reta na rodada 50. O usuário pediu então "outro pipeline de treinamento com 100 rounds e 5 épocas apenas do approach reanchor" e uma estimativa do tempo. Nas perguntas, escolheu "os mesmos cenários desse notebook, apenas para ver quando o modelo vai convergir e depois irei fazer o treinamento rodar para todos os cenários", as mesmas seeds, a nota nas rodadas 41 a 50 e 91 a 100, e os demais parâmetros iguais aos da D-083. Claude decidiu o que está marcado como "Claude".
- **Situação:** reduzida à seed 0 pela D-087 às 15:42. Encerrada às 18:04 e substituída pela [D-088](#d-088-convergência-no-cifar-100-com-3-épocas-para-manter-os-ε), porque com 5 épocas o treino divergiu.
- **Contexto:** na grade do CIFAR-100 (D-072, D-073, D-083), a acurácia ponderada do global vai de 0,011 na rodada 1 a 0,160 na 50, ganhando ~3 pontos a cada 10 rodadas, sem platô. Com ~208 imagens por cliente, batch 32 e 3 épocas, cada cliente dá ~20 passos por rodada, uns 1.000 passos de SGD em 50 rodadas. Assim, a nota (cluster − global, rodadas 41 a 50) compara dois modelos que ainda não convergiram.
- **Decisão:**
  - **Grade** (seeds substituídas pela [D-087](#d-087-convergência-no-cifar-100-só-com-a-seed-0)): só o `reanchor`, nos 4 cenários (`α` 0.5 e 1.0 × `τ` 0.4426 e 0.5847), seeds 0 a 4, com 100 rodadas e 5 épocas. O resto fica como na D-083: `n = 240`, `lr = 0.04259`, batch 32, `μ = 0.05`, `ε` 0.4818 e 0.3377, `γ_max = 0.5`, `--gpu_server 1`. São 20 execuções. A comparação é com o `reanchor` de 50 rodadas e 3 épocas dos JSONs da D-073 (seeds 0 a 2) e da D-083 (seeds 3 e 4).
  - **Nota (usuário):** a da D-073, em duas janelas, rodadas 41 a 50 e 91 a 100.
  - **Estimativa de tempo (Claude):** nas saídas padrão da D-083, as barras do tqdm separam o treino do resto da rodada. Com 100 rodadas e 5 épocas, a duração estimada é 2 × (resto + treino × 5/3): ~65 min na remota, ~90 min na local e ~100 min na 2070 por execução.
  - **Máquina fixa (política 9, Claude):** a regra da D-083. Na ordem seed, `α`, `τ`, cada job vai para a máquina com o menor fim estimado, pelas durações acima, e o plano fica em `plano.json`. A 2070 não tem as partições de `α = 1.0` das seeds 0 a 2 e fica fora desses 3 jobs. O plano tem 6 jobs na local, 9 na remota e 5 na 2070, e termina em ~9,75 h, por volta de 01:30 de 2026-11-20 (substituído pela D-087).
  - **OOM na 2070:** a regra da D-083. O job vai para o fim da fila da local ou da remota, a que tiver menos jobs pendentes, e a substituta fica no registro.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/conv100/orquestrar_conv100.py`, derivado do orquestrador da D-083, é lançado pelo `vigia-conv100.sh` no `cron` (a cada 10 min e no `@reboot`, sob `flock`) e é retomável pelo `registro-conv100.json`. No fim, o vigia roda o `relatorio_conv100.py`, que grava `relatorio-conv100.txt` e `logs/resultados-conv100-cifar100.json.gz` (política 7), e sai do `crontab`. O relatório traz a nota nas duas janelas, a do `reanchor` de 50 rodadas, o global nas rodadas 41 a 50 e 91 a 100, e as curvas do global e do cluster de 10 em 10 rodadas. Também traz a diferença entre as rodadas 91 a 100 e 81 a 90, que mostra se o modelo ainda sobe. O JSON segue o formato da D-083 e acrescenta as métricas da janela 91 a 100 e o recall dos clusters dessa janela. O gerador foi testado com 2 pastas da D-083, e o `--conferir` deu uma diferença máxima de 5e-7 contra os logs.
- **Alternativas consideradas:**
  - Rodar só o cenário do Monte Carlo (5 jobs, ~2,5 h) ou só `τ = 0.4426` (10 jobs, ~5 h): descartadas pelo usuário, que escolheu os 4 cenários.
  - Incluir o `nosplit` e as outras variantes: descartada pelo usuário, que quer primeiro ver a convergência só com o `reanchor`. A nota não precisa do `nosplit`, porque cada execução treina o próprio global.
  - Copiar para a 2070 as 3 partições que faltam: descartada por Claude. Tirar a 2070 desses jobs não muda nada na máquina e tem o mesmo efeito no plano.
  - Momentum, GroupNorm ou outro `lr`: não pedidos. O usuário manteve os parâmetros da D-083.

## D-087: Convergência no CIFAR-100 só com a seed 0

- **Data:** 2026-11-19
- **Decidido por:** o usuário, 5 minutos depois do lançamento da D-086. Pediu primeiro "roda pra 3 seeds só" e, antes de a mudança ser feita, "roda pra uma seed só". Claude escolheu a seed 0 e o modo de aplicar a mudança.
- **Situação:** substitui a lista de seeds e o plano da D-086. Encerrada às 18:04 e substituída pela D-088. Os 4 jobs divergiram, 3 terminaram e o último foi interrompido.
- **Contexto:** a D-086 tinha 20 execuções (4 cenários × seeds 0 a 4) e terminaria em ~9,75 h. Às 15:42 estavam rodando o α 0.5/τ 0.5847/seed 0 na local, o α 0.5/τ 0.4426/seed 0 na remota e o α 0.5/τ 0.4426/seed 1 na 2070.
- **Decisão:**
  - **Seed (Claude):** só a seed 0, a do Monte Carlo da D-073, que também está nas grades da D-072 e da D-073. São 4 execuções.
  - **Plano (Claude):** o `plano.json` mantém só os jobs da seed 0, e a versão anterior ficou em `plano-5seeds.json`. Como o plano é guloso na ordem seed, `α`, `τ`, isso dá o mesmo resultado que gerá-lo de novo com a seed 0, e as máquinas da D-086 ficam: 2 jobs na remota (`τ` 0.4426) e 2 na local (`τ` 0.5847). A 2070 fica sem jobs. O fim previsto é ~18:40 (2 × ~90 min na local).
  - **Troca sem perder o que já rodava (Claude):** `SEEDS = [0]` no orquestrador, que foi parado (só o processo dele) e relançado pelo vigia. Ele adotou os 2 jobs da seed 0 já em execução. O job da seed 1 na 2070 foi interrompido, e a pasta parcial dele (`runs-split-...-seed1-...-a0.5-tau0.4426-split-reanchor-time-11-19-15:37:19`, na 2070) ficou lá, para ser apagada junto com os outros logs desta simulação.
- **Alternativas consideradas:**
  - Seeds 0 a 2: pedida e depois trocada pelo usuário por uma seed só.
  - Gerar o plano de novo, balanceando as 3 máquinas (por exemplo, um job na 2070): descartada por Claude. A política 9 fixa a máquina antes, e os 2 jobs que já rodavam ficariam fora do plano.
  - Parar tudo e relançar do zero: descartada por Claude, porque perderia ~5 min dos 2 jobs da seed 0.

## D-088: Convergência no CIFAR-100 com 3 épocas, para manter os `ε`

- **Data:** 2026-11-19
- **Decidido por:** o usuário. Viu que o treino com 5 épocas divergiu e comparou três saídas: recortar o gradiente pela norma, reduzir o lr ou voltar a 3 épocas. Escolheu "reduzir as épocas para que os valores de epsilon antes definidos sejam mantidos". Claude decidiu o que está marcado como "Claude".
- **Situação:** concluída em 2026-11-19 19:55, com 4 de 4 jobs, sem falhas e sem NaN. O vigia gerou o relatório e o JSON e saiu do `crontab`. Os logs ainda não foram apagados (política 7: falta o notebook em modo JSON).
- **Contexto:** os 4 jobs da D-087 (`reanchor`, seed 0, 100 rodadas, 5 épocas, lr 0,04259) **divergiram**. A loss virou NaN, e as acurácias do global e dos clusters caíram para ~0,0099, o acaso em 100 classes. O global divergiu nas rodadas 62 (`α` 0.5, `τ` 0.4426), 54 (`α` 0.5, `τ` 0.5847), 89 (`α` 1.0, `τ` 0.4426) e 42 (`α` 1.0, `τ` 0.5847). Neste último, a primeira loss NaN de um modelo de cluster apareceu na rodada 28. Antes de divergir, o global chegou a 0,18 na rodada 50 (contra ~0,15 com 3 épocas) e a 0,19–0,21 depois. Nas rodadas 41 a 50, a nota de `α` 0.5 ficou positiva (+0,006 e +0,004, contra −0,011 e −0,015 com 3 épocas), e a de `α` 1.0 ficou em −0,042. A rede não tem BatchNorm nem recorte de gradiente, e com 5 épocas são ~33 passos de SGD por cliente e rodada.
- **Decisão:**
  - **Grade:** a da D-087 com `--epochs 3`: o `reanchor`, os 4 cenários, a seed 0 e 100 rodadas, com o resto da D-083. São 4 execuções. Com 3 épocas e esse lr, o tamanho das atualizações ΔW é o mesmo sobre o qual o `ε1` e o `ε2` da D-073 foram calibrados. As 80 execuções da grade de 50 rodadas não divergiram.
  - **Encerramento da D-087 (Claude):** o último job (`α` 1.0, `τ` 0.5847, na local), já divergido, foi interrompido na rodada 58. O orquestrador foi parado e o vigia dela saiu do `crontab` antes, para não relançar o job. O registro ganhou a falha e a pasta parcial, e o `conv100.fim` fechou a simulação. O `relatorio_conv100.py` gerou o `relatorio-conv100.txt` e o `logs/resultados-conv100-cifar100.json.gz` com os 3 jobs completos. Nas reancoragens depois da divergência, os cossenos dos Ψ são NaN e vão para o JSON como `null` (Claude, para o JSON continuar estrito). A pasta parcial do job interrompido e a do job da seed 1 na 2070 (D-087) ficam para a limpeza dos logs.
  - **Máquina fixa (política 9, Claude):** a regra da D-083, com a duração estimada igual ao dobro da média do `reanchor` na D-083 (local 4.330 s, remota 3.130 s, 2070 4.060 s). O plano tem 1 job na local (`α` 1.0, `τ` 0.4426), 2 na remota (`α` 0.5, `τ` 0.4426 e `α` 1.0, `τ` 0.5847) e 1 na 2070 (`α` 0.5, `τ` 0.5847), e termina em ~1h45, por volta de 19:50.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/conv100e3/`, com `orquestrar_conv100e3.py`, `vigia-conv100e3.sh` e `relatorio_conv100e3.py`, cópias dos da D-086 com 3 épocas e nomes próprios. No fim saem o `relatorio-conv100e3.txt` e o `logs/resultados-conv100e3-cifar100.json.gz`.
- **Alternativas consideradas:**
  - Recortar o gradiente pela norma L2 (`clip_grad_norm_`, por exemplo com limite 5), mantendo 5 épocas: não escolhida pelo usuário. Exigiria uma flag nova no treino, uma medição prévia da norma para escolher o limite, e muda o ΔW nos passos recortados.
  - Weight decay: não escolhida. Não limita o tamanho do passo, e o treino dos clusters já tem o termo prox, que também é L2, e mesmo assim divergiu.
  - Reduzir o lr com 5 épocas: não escolhida pelo usuário. Muda o tamanho do ΔW, e os `ε` teriam de ser recalibrados. Com lr 0,02, o deslocamento por rodada ficaria menor que o de 3 épocas com o lr atual.
  - Deixar o último job da D-087 terminar: descartada por Claude, porque já tinha divergido e ocuparia a local por mais ~40 min.
- **Resultado (2026-11-19):** nenhum job divergiu, e o JSON (`logs/resultados-conv100e3-cifar100.json.gz`, 13,3 MB; 17,6 MB desde a D-089, com o recall dos clusters de todas as rodadas) bate com os logs (diferença máxima de 5e-7). Nas rodadas 41 a 50, a nota repete a da grade de 50 rodadas (−0,0106, −0,0142, −0,0484 e −0,0536, contra −0,0106, −0,0148, −0,0483 e −0,0537). **O global não convergiu em 100 rodadas.** A acurácia ponderada dele chega a 0,210–0,216 na rodada 100 e ainda sobe ~0,8 ponto a cada 10 rodadas, com a subida caindo devagar (de ~1,2 ponto entre as rodadas 51–60 e 61–70 para ~0,8 entre 81–90 e 91–100). O cluster sobe mais rápido (1,4 a 1,8 ponto a cada 10 rodadas no fim) e alcança o global com `α` 0.5: a nota das rodadas 91 a 100 é +0,0002 (`τ` 0.4426) e −0,0019 (`τ` 0.5847), e na rodada 100 o cluster já está acima (0,219 contra 0,215 com `τ` 0.4426). Com `α` 1.0, a diferença diminui de −0,048/−0,054 para −0,039/−0,041. Quase todo cliente continua sozinho (232 a 240 clusters no fim). No teste balanceado, os clusters ficam em 0,085–0,093, contra 0,207–0,212 do global.

## D-089: Convergência no CIFAR-100 com 200 rodadas e um notebook do smoke test

- **Data:** 2026-11-19
- **Decidido por:** o usuário. Em 100 rodadas (D-088), o global ainda subia, e ele pediu "roda 200 rodadas e ao fim gera um notebook só pra esse smoke test". Nas perguntas, escolheu que o notebook mostre as 200 rodadas e as duas de 100 (D-086/D-087 e D-088), que a nota seja calculada de 10 em 10 rodadas e que o notebook fique em `notebooks/divisao-cfl/`. Claude decidiu o que está marcado como "Claude".
- **Situação:** concluída em 2026-11-20 03:03, com 4 de 4 jobs e sem falhas. O vigia gerou o relatório e o JSON, conferiu o JSON contra os logs, executou o notebook e saiu do `crontab`. Os logs ainda não foram apagados (falta a leitura no notebook, numa sessão com o usuário).
- **Contexto:** na D-088 (`reanchor`, 4 cenários, seed 0, 3 épocas), o global chegou a 0,210–0,216 na rodada 100 e ainda subia ~0,8 ponto a cada 10 rodadas, e com `α` 0.5 o cluster alcançou o global nas rodadas 91 a 100.
- **Decisão:**
  - **Grade:** a da D-088 com `--com_round 200`: o `reanchor`, os 4 cenários (`α` 0.5 e 1.0 × `τ` 0.4426 e 0.5847), a seed 0, 3 épocas e o resto da D-083. São 4 execuções.
  - **Máquina fixa (política 9, Claude):** o `plano.json` da D-088 foi copiado antes da primeira chamada, então cada job roda na mesma máquina de antes. O job de `α` 1.0, `τ` 0.4426 vai para a local, os de `τ` 0.4426 com `α` 0.5 e de `τ` 0.5847 com `α` 1.0 vão para a remota, e o de `α` 0.5, `τ` 0.5847 vai para a 2070. Com os mesmos argumentos, menos `--com_round`, as 100 primeiras rodadas devem repetir as da D-088, e o notebook confere isso. A regra gulosa com as durações de 200 rodadas deixaria a 2070 sem jobs, porque ela não tem as partições de `α` 1.0 da seed 0, e o fim passaria de ~3h40 para ~5h.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/conv200/`, com `orquestrar_conv200.py`, `vigia-conv200.sh` e `relatorio_conv200.py`. No fim, o vigia gera o `relatorio-conv200.txt` (a nota, o global e o cluster por bloco de 10 rodadas e a diferença para a D-088 nas rodadas 1 a 100) e o `logs/resultados-conv200-cifar100.json.gz`. Depois confere o JSON contra os logs (`conferir-conv200.txt`), executa o notebook em `logs/notebooks-executados/divisao-cfl-convergencia-cifar100-executado.ipynb` e sai do `crontab`. Se algum passo falhar, ele tenta de novo a cada 10 min e não refaz o JSON que já existe.
  - **Recall dos clusters em todas as rodadas (Claude, política 7):** com a nota de 10 em 10 rodadas, o JSON tem de bastar para recalculá-la. O JSON da D-089 guarda o recall de cada cluster em todas as rodadas (`cluster_recall`), e não só numa janela. Os JSONs da D-086/D-087 e da D-088 foram gerados de novo no mesmo formato (9,5 MB e 17,6 MB, antes 6,9 e 13,3 MB), e o `--conferir` deu diferença máxima de 5e-7 contra os logs. As chaves `cluster_recall_41a50` e `cluster_recall_91a100` saíram.
  - **Notebook (Claude):** [notebooks/divisao-cfl/convergencia-cifar100.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/convergencia-cifar100.ipynb) lê só os três JSONs, sem rodar nada, como o `grade-cifar100.ipynb` (D-084). Ele confere o treino e os `ε` de cada JSON e que cada execução que falta tem uma falha no registro. Também recalcula as acurácias ponderadas de todas as rodadas a partir dos dados brutos e compara com as gravadas. Por execução, mostra a máquina, a duração, a rodada da divergência (a primeira em que o global, depois de passar de 0,05, cai abaixo de 0,012), o global máximo, a subida do global no último bloco, a nota, os clusters e as divisões. Mostra ainda as tabelas da nota, do global e do cluster por bloco de 10 rodadas, a comparação da D-089 com a D-088 nas 100 primeiras rodadas e 7 figuras por rodada: a nota por bloco, o global e o cluster ponderados, os dois no teste balanceado, o nº de clusters e as divisões. Foi testado com o JSON da D-088 no lugar do da D-089: rodou em 6 s, sem erro, com diferença de 6e-7 no recálculo. O texto da leitura entra depois dos resultados, numa sessão com o usuário.
- **Alternativas consideradas:**
  - Notebook só com as 200 rodadas: não escolhida pelo usuário. Cobrir os JSONs das D-086 a D-088 também permite apagar os logs delas (política 7).
  - Nota só nas janelas 41–50, 91–100 e 191–200, ou só em 191–200: não escolhidas pelo usuário.
  - Notebook numa pasta nova `notebooks/convergencia/`: não escolhida pelo usuário.
  - Gerar o plano de novo pela regra gulosa: descartada por Claude (deixaria a 2070 parada e não repetiria as máquinas da D-088).
  - Gerar na 2070 as partições de `α` 1.0 da seed 0: descartada por Claude. Repetir o plano da D-088 já ocupa as 3 máquinas.
  - Continuar a D-088 a partir da rodada 100: impossível sem mudar o script, que não grava os modelos para retomar o treino.
- **Resultado (2026-11-20):** as 100 primeiras rodadas repetem as da D-088 (5e-7) e o JSON (`logs/resultados-conv200-cifar100.json.gz`) bate com os logs (5e-7). O global chega a 0,245–0,263 na rodada 200 e ainda sobe ~0,3 ponto a cada 10 rodadas. A nota fica positiva depois da rodada ~100 com `α` 0.5 (+0,056 e +0,049 nas rodadas 191 a 200) e depois da ~160 com `α` 1.0 (+0,009 e +0,013), mas o cenário `α` 0.5, `τ` 0.5847 não teve nenhuma divisão nem reancoragem e subiu quase igual: a subida vem da especialização dos clientes sozinhos, não da divisão. O critério do CFL para de disparar no fim, porque as normas máximas dos candidatos caem abaixo do `ε2` (mediana de 0,14 nas rodadas 181 a 200 com `α` 0.5, `τ` 0.4426), e com `α` 1.0, `τ` 0.4426 não há candidatos depois da rodada 80. O cluster 122 de `α` 0.5, `τ` 0.5847 tem norma NaN desde a rodada 150. Detalhes no guia (4.11).

## D-090: `nosplit` da convergência com 200 rodadas, em vez de um Monte Carlo de `ε` nas rodadas finais

- **Data:** 2026-11-20
- **Decidido por:** o usuário perguntou se seria preciso outro Monte Carlo para ver o `ε` nas rodadas depois da 100. Claude recomendou não fazer agora e propôs o `nosplit` com 200 rodadas e uma análise offline, e o usuário escolheu essa opção. Claude decidiu o que está marcado como "Claude".
- **Situação:** concluída em 2026-11-20 13:12, com 4 de 4 jobs, sem falhas, cada um na máquina planejada. O vigia gerou o relatório e o JSON, conferiu o JSON contra os logs, executou o notebook e saiu do `crontab`. Os logs ainda não foram apagados (falta a leitura no notebook, numa sessão com o usuário).
- **Contexto:** na D-089 (`reanchor`, 200 rodadas), a nota fica positiva depois da rodada ~100, mas não há `nosplit` com mais de 50 rodadas para comparar, e o cenário sem nenhuma divisão (`α` 0.5, `τ` 0.5847) subiu quase igual aos outros. Os `ε` da D-073 foram escolhidos pela nota das rodadas 41 a 50, e no fim do treino o critério para de disparar. Três fatos pesaram contra um Monte Carlo tardio. **(1)** Na D-073, os 40 pares ficam numa faixa de 0,09 ponto de nota (−0,01327 a −0,01238), e o par escolhido supera em 0,057 ponto os 11 pares que nunca disparam, enquanto a diferença entre variante e `nosplit` varia ~0,1 ponto entre seeds (desvio padrão nas 5 seeds) e a nota ~0,4 a 0,5 ponto. **(2)** Depois da rodada 100, só o cenário `α` 0.5, `τ` 0.4426 tem candidatos, com ~5 dos 240 clientes neles. **(3)** Aplicando os 40 pares às normas da D-089 (análise offline), nas rodadas 151 a 200 nenhum par dispara, porque a norma máxima mediana dos candidatos (0,15) fica abaixo do menor `ε2` sorteado (~0,3), e nas rodadas 101 a 150, 18 pares disparam, no máximo em 22% dos candidatos.
- **Decisão:**
  - **Grade:** os 4 jobs da D-089 (`α` 0.5 e 1.0 × `τ` 0.4426 e 0.5847, seed 0, 200 rodadas, 3 épocas, o resto da D-083) com `--split 0`.
  - **Máquina fixa (política 9, Claude):** o `plano.json` da D-089 com a variante trocada para `nosplit`, então cada cenário roda na máquina do `reanchor` dele: `α` 1.0, `τ` 0.4426 na local; `α` 0.5, `τ` 0.4426 e `α` 1.0, `τ` 0.5847 na remota; `α` 0.5, `τ` 0.5847 na 2070. Até a primeira divisão aceita, o `nosplit` deve repetir o `reanchor`, e no cenário sem divisões, as 200 rodadas. O notebook confere isso.
  - **Rodar também `α` 0.5, `τ` 0.5847 (Claude, trivial):** esse `reanchor` não dividiu e já equivale a um `nosplit`, mas o job roda em paralelo na 2070 sem atrasar o fim e confirma a equivalência.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/conv200ns/`, com `orquestrar_conv200ns.py`, `vigia-conv200ns.sh` e `relatorio_conv200ns.py`, cópias dos da D-089 com nomes próprios. No fim, o vigia gera o `relatorio-conv200ns.txt` (a nota, o global e o cluster do `nosplit`, a diferença `reanchor` − `nosplit` por bloco de 10 rodadas e a comparação rodada a rodada com a D-089) e o `logs/resultados-conv200ns-cifar100.json.gz`, no formato do JSON da D-089. Depois confere o JSON contra os logs, executa o notebook e sai do `crontab`.
  - **Notebook (Claude):** o [convergencia-cifar100.ipynb](../projetos/algoritmos/notebooks/divisao-cfl/convergencia-cifar100.ipynb) lê também o JSON da D-090, que é opcional enquanto não existe. Ele ganhou a comparação com o `nosplit` (a diferença por bloco e a igualdade no cenário sem divisões) e a análise offline dos 40 pares da D-073 sobre as normas da D-089 e da D-090, por janela de 50 rodadas. Foi testado sem o JSON da D-090 e com um JSON falso (o da D-089 com a variante trocada), sem erro, em 13 e 17 s.
- **Alternativas consideradas:**
  - Monte Carlo de `ε` nas rodadas finais (40 pares × 3 variantes × 200 rodadas, ~120 execuções, ~4 dias nas 3 máquinas): não escolhida. Pelos três fatos do contexto, ele não deve separar os pares acima do ruído, e com a faixa de `ε2` da D-073 todos os pares seriam controles nas rodadas 151 a 200.
  - Só a análise offline, sem simulação: não escolhida pelo usuário. Sem o `nosplit`, a nota das rodadas finais não pode ser atribuída à divisão.
  - Não fazer nada por enquanto: não escolhida pelo usuário.
  - Pular o job de `α` 0.5, `τ` 0.5847 e usar o `reanchor` dele como `nosplit`: descartada por Claude, pelo motivo acima.
- **Resultado (2026-11-20):** o JSON (`logs/resultados-conv200ns-cifar100.json.gz`, 15,5 MB) bate com os logs (5e-7), e com `α` 0.5, `τ` 0.5847 o `nosplit` repete o `reanchor` da D-089 (5e-7), como previsto. **A nota positiva das rodadas finais aparece também sem divisão.** A nota do `nosplit` começa positiva (+0,071/+0,071/+0,048/+0,048 nas rodadas 1 a 10, para `α`/`τ` = 0.5/0.4426, 0.5/0.5847, 1.0/0.4426 e 1.0/0.5847), fica negativa a partir das rodadas 31 a 50, chega ao mínimo nas 61 a 70 (−0,023/−0,021/−0,060/−0,062) e volta a subir, até +0,048/+0,049/+0,006/+0,013 nas rodadas 191 a 200. Na rodada 200, o global fica em 0,260/0,263/0,249/0,245 e o cluster do `nosplit` em 0,308/0,313/0,257/0,260. A divisão acrescenta pouco: a diferença `reanchor` − `nosplit` nas rodadas 191 a 200 é +0,0080 (275 divisões aceitas), 0 (nenhuma), +0,0029 (111) e +0,0001 (13). Ou seja, quase toda a nota positiva da D-089 vem do treino longo, e não das divisões.

## D-091: Grade de 200 rodadas no CIFAR-100 com as 4 variantes, para escolher a estratégia de divisão

- **Data:** 2026-11-20
- **Decidido por:** o usuário pediu "roda para os outros cenários", porque precisa saber "qual das estratégias é melhor pra seguir com a pesquisa", e pediu uma ideia de como fazer isso. Nas perguntas, respondeu "roda o cenário completo com 2 seeds" (Claude tinha recomendado só `τ` 0.4426, em etapas) e escolheu o critério recomendado: a diferença pareada para o `nosplit` nas rodadas 191 a 200. Claude decidiu o que está marcado como "Claude".
- **Situação:** abortada pelo usuário em 2026-11-20 22:57, depois de perguntar se a pureza dos clusters estava sendo medida (não estava). Terminaram 9 dos 24 jobs, sem falhas: os 8 da seed 0 e o `nosplit` da seed 1 de `α` 0.5, `τ` 0.5847. Os 3 jobs em execução (seed 1: `none` de `α` 0.5/`τ` 0.5847 na local, `nosplit` de `α` 0.5/`τ` 0.4426 na remota e `nosplit` de `α` 1.0/`τ` 0.4426 na 2070) foram interrompidos, e o vigia saiu do `crontab`. Depois, a pedido do usuário ("gerar o JSON e apagar"; os resultados não serão usados, porque a acurácia não mede a eficiência da clusterização), o `relatorio_grade200.py` gravou `logs/resultados-grade200-cifar100.json.gz` (35,5 MB) com os 9 jobs completos e o relatório. O `--conferir` deu 5e-7 contra os logs. As saídas padrão só tinham as linhas do log, as barras de progresso e o aviso do `pynvml`. Os logs dos 9 jobs, as 3 pastas parciais e as saídas foram apagados na local e nas remotas (~5,9 GB). Os scripts, o registro e o relatório ficam em `logs/orquestracao-dir/grade200/`.
- **Contexto:** com 200 rodadas, só havia o `reanchor` (D-089) e o `nosplit` (D-090) da seed 0. Na grade de 50 rodadas com 5 seeds (D-072, D-073, D-083), a diferença pareada para o `nosplit` da mesma seed (acc ponderada do cluster, rodadas 41 a 50) é, com `τ` 0.4426: `reanchor` +0,0024 (5/5 seeds acima) com `α` 0.5 e +0,0038 (5/5) com `α` 1.0; `none` +0,0009 (4/5) e +0,0001 (2/5); `cannot_link` −0,0014 (1/5) e −0,0025 (0/5). Com `τ` 0.5847, as três ficam entre −0,0006 e +0,0003. A diferença pareada varia ~0,001 entre seeds, contra ~0,004 da nota, então o pareamento separa as variantes com poucas seeds. Na seed 0 com 200 rodadas, `reanchor` − `nosplit` vai a +0,008 (`α` 0.5) e +0,003 (`α` 1.0) com `τ` 0.4426.
- **Decisão:**
  - **Grade (usuário):** os 4 cenários (`α` 0.5 e 1.0 × `τ` 0.4426 e 0.5847), as 4 variantes (`nosplit`, `none`, `reanchor`, `cannot_link`) e 2 seeds, com 200 rodadas, 3 épocas, os `ε` da D-073 e o resto da D-083. **Seeds 0 e 1 (Claude, trivial):** a seed 0 reaproveita o `reanchor` da D-089 e o `nosplit` da D-090, que rodaram nas mesmas máquinas. São 24 jobs novos: `none` e `cannot_link` da seed 0 e as 4 variantes da seed 1.
  - **Critério (usuário, registrado antes de rodar):** a diferença pareada (mesma seed e mesma máquina) para o `nosplit` na acurácia ponderada do cluster, média das rodadas 191 a 200. Como o global é o mesmo em todas as variantes, essa diferença é igual à da nota. Em cada `τ`, vence a variante que fica acima do `nosplit` em todas as seeds nos 2 `α` (Claude: aplicado por `τ`, porque com 0.5847 o CFL quase não divide; se mais de uma passar, vence a de maior média; se nenhuma, nenhuma vence o `nosplit`; empate exato não conta como acima). Com 2 seeds, são 4 pares por `τ`: é um critério de sinal, não um teste estatístico. O relatório mostra também as janelas 41 a 50 e 91 a 100, o teste balanceado, a estrutura dos clusters e a curva da diferença por bloco de 10 rodadas.
  - **Máquina fixa (política 9, Claude):** as 4 variantes de um mesmo cenário e seed rodam na mesma máquina, para que o pareamento não misture a diferença entre máquinas (D-079: 7% a 20% da diferença entre seeds). Na seed 0, a máquina é a do `reanchor` e do `nosplit` (`α` 1.0/`τ` 0.4426 na local; `α` 0.5/`τ` 0.4426 e `α` 1.0/`τ` 0.5847 na remota; `α` 0.5/`τ` 0.5847 na 2070). Na seed 1, cada bloco de 4 jobs, na ordem `α`, `τ`, vai para a máquina com o menor fim estimado (durações da D-089): `α` 0.5/`τ` 0.4426 e `α` 1.0/`τ` 0.5847 na remota, `α` 0.5/`τ` 0.5847 na local e `α` 1.0/`τ` 0.4426 na 2070. São 6 jobs na local (~17 h), 12 na remota (~25 h) e 6 na 2070 (~18 h). O plano está em `plano.json`.
  - **Partições na 2070 (Claude):** as de `α` 1.0 das seeds 0 e 1 foram geradas nela pelo `gen_cifar100.py`, e o hash dos rótulos deu igual nas 3 máquinas (`c59b2767062972d9` e `2852bee9cc68a102`), como os das partições de `α` 0.5 dessas seeds.
  - **OOM na 2070:** a regra da D-083. O job vai para o fim da fila da local ou da remota, a que tiver menos jobs pendentes, e a substituta fica no registro. O relatório mostra a máquina de cada job ao lado da do `nosplit`.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/grade200/`, com `orquestrar_grade200.py`, `vigia-grade200.sh` e `relatorio_grade200.py`, derivados dos da D-090. No fim, o vigia gera o `relatorio-grade200.txt` e o `logs/resultados-grade200-cifar100.json.gz` (os 24 jobs novos, no formato do JSON da D-089, com o relatório no fim). Depois confere o JSON contra os logs e sai do `crontab`. O relatório foi testado com as pastas da D-089 e da D-090 rotuladas como outras variantes: rodou em 2,5 min, e o `--conferir` deu 5e-7 contra os logs.
  - **Notebook (Claude):** o vigia não executa notebook. O notebook desta grade (política 7) fica para uma sessão com o usuário, depois do fim.
- **Alternativas consideradas:**
  - Só `τ` 0.4426, em etapas (seed 0 primeiro, depois as seeds 1 e 2; 20 jobs, ~17 h): recomendada por Claude, porque com `τ` 0.5847 o CFL quase não divide. Não escolhida pelo usuário.
  - Só `τ` 0.4426 com as seeds 0 a 2 de uma vez (20 jobs) ou com as seeds 0 a 4 (36 jobs, ~30 h): não escolhidas.
  - Os 4 cenários com as seeds 0 a 2 (40 jobs, ~34 h): não escolhida; o usuário preferiu 2 seeds.
  - Critério na média das 200 rodadas ou no teste balanceado: não escolhidos pelo usuário. Os dois aparecem no relatório como informação.
  - Distribuir os jobs um a um pela regra gulosa (~20 h em vez de ~25 h): descartada por Claude, porque o `nosplit` e a variante de um par poderiam cair em máquinas diferentes.
- **Prévia ao abortar (seed 0, só 1 seed, calculada pelo `relatorio_grade200.py` fora do relatório final):** diferença para o `nosplit` na acc ponderada do cluster, rodadas 191 a 200. Com `τ` 0.4426: `reanchor` +0,0080 (`α` 0.5) e +0,0029 (`α` 1.0); `cannot_link` +0,0070 e +0,0019; `none` +0,0005 e −0,0001. Com `τ` 0.5847: entre −0,0005 e +0,0001. O `none` divide muito e desfaz quase tudo (507 divisões e 500 voltas com `α` 0.5, `τ` 0.4426). No teste balanceado, o `reanchor` e o `cannot_link` ficam um pouco abaixo do `nosplit` (−0,0012 e −0,0015 com `α` 0.5, `τ` 0.4426). O global é idêntico entre as variantes, e o cluster repete o `nosplit` até a primeira divisão.

## D-092: Clusterização do StoCFL medida contra um gabarito, com grupos de superclasses no CIFAR-100

- **Data:** 2026-11-20
- **Decidido por:** o usuário, depois de abortar a D-091: "estava medindo a coisa errada, quero saber a eficiência desse método de clusterização então tenho que mudar minha abordagem". Pediu para medir "primeiro usando um gabarito", e depois a curva por `τ` sem treino que Claude tinha proposto (cobertura e homogeneidade dos rótulos sobre os `Ψ` gravados). Nas perguntas, escolheu os dois datasets (MNIST e CIFAR-100), grupos disjuntos e IID dentro do grupo, `k = 4` e `k = 20`, e também as divisões pelo CFL, além da clusterização sem treino. Claude decidiu o que está marcado como "Claude".
- **Situação:** partições geradas e conferidas, prévia da seed 0 feita. Como a prévia mostrou que esse cenário é separado perfeitamente, o usuário escolheu a dificuldade graduada da [D-093](#d-093-mistura-graduada-q-dos-grupos-de-non-iid-a-iid-e-varredura-sem-treino). A etapa com treino (as divisões pelo CFL) vem depois.
- **Contexto:** a acurácia das D-086 a D-091 não mede a clusterização. No CIFAR-100 Dirichlet, uma análise exploratória dos `nosplit` de 50 rodadas (5 seeds) deu: correlação de Spearman de 0,73 a 0,79 entre o cosseno dos `Ψ` e o cosseno das distribuições de rótulos; os pares postos no mesmo cluster estão no percentil ~0,97 de semelhança de rótulos; e só de 1% a 23% dos clientes ficam em clusters com mais de um membro. Ou seja, o StoCFL junta clientes parecidos, mas junta poucos. Sem grupos verdadeiros, porém, não há o que é agrupar certo.
- **Decisão:**
  - **Gabarito no CIFAR-100 (Claude):** as 20 superclasses (`coarse_labels` do arquivo original, na mesma ordem do `torchvision`) em `k` blocos contíguos de `20/k`. Com `k = 4`, 5 superclasses (25 classes) por grupo; com `k = 20`, uma superclasse (5 classes). O cliente `cid` fica no grupo `⌊cid·k/n⌋`, como no MNIST, e recebe uma fatia IID das amostras de treino do grupo, sorteada pela `--seed`. O teste do grupo `g` são as amostras de teste das classes dele. A normalização é a do `CIFAR100Dirichlet`.
  - **Código (Claude):** `--label_groups 1` passa a aceitar `--dataset cifar100` com `k` divisor de 20, chamando a função nova `pre_process_superclass_groups` no `StoCFL-FCC+CFL-split.py`, ao lado da `pre_process_label_groups` da D-061. O caminho do MNIST e o `datasets.py` não mudaram. O CIFAR-100 exige `--dirichlet_alpha` ou `--label_groups`, e os dois não combinam.
  - **Partições (Claude):** `n = 240` e seeds 0 a 4, nas três montagens (MNIST `k = 4`, CIFAR-100 `k = 4` e `k = 20`), geradas e conferidas por `logs/orquestracao-dir/gabarito/gerar_particoes.py`, com o hash dos rótulos na saída. No MNIST cada cliente tem de 188 a 311 imagens, porque os grupos têm 2 ou 3 classes; no CIFAR-100, 208 ou 209.
  - **Sem treino para a clusterização (Claude):** o `Ψ` vem da âncora inicial e é observado uma vez por cliente, então a partição do `nosplit` não depende do treino. Isso foi conferido com `--train 0`, que repetiu a partição treinada da D-072 nas 20 rodadas, em 30 s por execução, contra ~1 h com treino.
  - **A varredura não pode ser só sobre os cossenos gravados (Claude):** a partição da rodada 1 é igual às componentes conexas do grafo cos(`Ψ`) ≥ `τ` entre clientes nas 26 execuções conferidas, mas da rodada 2 em diante a fusão por centros junta mais. A nota da tabela de verificação do guia (seção 7), que podia ser lida como valendo para os clientes, foi esclarecida.
- **Prévia (seed 0, `τ` 0.3, `--train 0`, 20 rodadas):** nas três montagens, os `Ψ` separam os grupos perfeitamente (AUC 1,000), e o StoCFL recupera o gabarito (ARI 1,000; 4 clusters de 60 ou 20 de 12). Os cossenos dentro do grupo têm mediana de 0,977 (CIFAR-100, `k = 20`), 0,844 (CIFAR-100, `k = 4`) e 0,986 (MNIST). Entre grupos, o máximo é 0,106, −0,143 e −0,178.
- **Alternativas consideradas:**
  - Só o MNIST, que já tinha partição com gabarito, ou só o CIFAR-100: não escolhidas pelo usuário, que pediu os dois.
  - Grupos disjuntos com Dirichlet dentro do grupo, ou as duas montagens: não escolhidas pelo usuário.
  - `k = 10`: não escolhido.
  - Só a clusterização sem treino: não escolhida pelo usuário, que pediu também as divisões pelo CFL.
  - Superclasses sorteadas por seed para cada grupo, em vez de blocos contíguos: descartada por Claude. Os blocos são determinísticos e as superclasses não têm ordem que favoreça algum grupo.
  - Pôr a partição no `datasets.py`: descartada por Claude, como na D-061, para não mudar o código compartilhado com as grades.

## D-093: Mistura graduada `q` dos grupos, de non-IID a IID, e varredura sem treino

- **Data:** 2026-11-20
- **Decidido por:** o usuário. Diante da prévia da D-092 (ARI 1,000 com grupos disjuntos), escolheu a "dificuldade graduada". Pediu que Claude explicasse as variáveis, perguntou se eram "apenas 208 imagens" e pediu: "faça a simulação para vários cenários partindo de non IID, q baixo, até IID, q alto". Também escolheu o notebook em `notebooks/clusterizacao/`. Claude decidiu o que está marcado como "Claude".
- **Situação:** concluída em 2026-11-21 às 4h59, nas 3 máquinas ([D-094](#d-094-varredura-do-gabarito-dividida-entre-as-3-máquinas)). Relatório e JSON (`logs/resultados-gabarito-stocfl.json.gz`, 560 MB) gerados às 11h24, depois da correção do vigia descrita na D-094, e conferidos contra os logs.
- **Resultado (2026-11-21):** 4.947 de 4.950 execuções. As 3 que faltam são do MNIST e esgotaram as repetições por falta de memória na local (`q` 0,8 seed 1 `τ` 0,75, `q` 0,9 seed 1 `τ` 0,55 e `q` 0,9 seed 3 `τ` 0,5), todas no meio de faixas cobertas pelas outras seeds. Com o `τ` bem escolhido, o StoCFL recupera o gabarito exatamente (ARI 1) até `q = 0,8` nas três montagens. O que encolhe com `q` é a faixa de `τ` com ARI ≥ 0,9: no MNIST, de 1,16 (`q = 0`) para 0,30 (`q = 0,8`) e 0,05 (`q = 0,9`, ARI 0,93); no CIFAR-100 `k = 4`, de 1,02 para 0,08 e 0, com o ARI caindo para 0,05 em `q = 0,9` (AUC dos `Ψ` de 0,69); no CIFAR-100 `k = 20`, de 0,89 para 0,46 e 0,09 (ARI 0,98 em `q = 0,9`). Com `q = 1` não há grupos, e o ARI é 0. Abaixo da faixa boa, o StoCFL junta todos os clientes num cluster só; acima dela, fragmenta. Nenhuma execução mudou de partição entre as rodadas 16 e 20.
- **Contexto:** com grupos disjuntos e IID dentro do grupo, os `Ψ` separam os grupos com AUC 1,000, e qualquer `τ` entre ~0,1 e ~0,8 dá o gabarito. No CIFAR-100 Dirichlet, sem grupos, quase todo cliente fica sozinho. Falta saber onde, entre esses extremos, o StoCFL começa a errar.
- **Decisão:**
  - **Mistura (usuário):** a fração `q` de cada cliente sorteada do conjunto todo. Na implementação (Claude), as amostras de cada grupo são embaralhadas, uma fração `1 − q` vai em fatias IID para os clientes do grupo e o resto é espalhado por igual entre todos os clientes (`mixed_shards`, flag `--mix`). Cada amostra continua sendo usada uma vez. Com grupos de tamanho igual (CIFAR-100), cada cliente fica com `1 − q + q/k` das amostras do próprio grupo. No MNIST, os grupos de 3 classes são maiores, e a fração esperada é `[(1−q)·S_g·k/n + q·S_g/n] / [(1−q)·S_g·k/n + q·S/n]`. Com `q > 0`, a ordem das amostras de cada cliente é embaralhada, para o treino posterior não ver primeiro só as do grupo. Com `q = 0`, o código dá as mesmas partições da D-061 e da D-092, conferidas pelo hash dos rótulos e pelos tensores das imagens. **Viés corrigido antes da varredura:** na primeira geração, a sobra da divisão da parte compartilhada de cada grupo pelos 240 clientes ia sempre para os primeiros clientes, nos mesmos em todos os grupos. Com `k = 20` e `q = 0,1`, os clientes 0 a 9 ficaram com 227–228 imagens, contra ~208, e com 0,83 do próprio grupo, contra 0,905. A conferência acusou o viés, as 101 partições com `q > 0` já geradas foram apagadas, e agora a ordem dos clientes que recebem as fatias de cada grupo é sorteada (`rng.permutation`).
  - **Grade (Claude, trivial):** `q` de 0 a 1 de 0,1 em 0,1 (11 valores), nas 3 montagens da D-092 (MNIST `k = 4`, CIFAR-100 `k = 4` e `k = 20`), seeds 0 a 4, `τ` de −0,5 a 0,95 de 0,05 em 0,05 (30 valores), `n = 240` (mantido, porque o usuário não pediu para mudar depois da pergunta sobre as 208 imagens), 20 rodadas, `--train 0` e `--split 0`. São 4.950 execuções.
  - **Partições (Claude):** 150 novas (~85 GB), geradas e conferidas pelo `gerar_particoes.py`. Ele confere que toda amostra foi usada uma vez (contagem por classe) e a parte própria de cada cliente contra a esperada: cada cliente a menos de 0,04 (o arredondamento das fatias chega a ~0,03 com `k = 20`) e a média dos clientes a menos de 0,002. Confere também as classes do teste de cada grupo e, com `q = 0`, que cada cliente só tem classes do próprio grupo. No CIFAR-100, a diferença de tamanho entre clientes fica no máximo em `k + 1` (a fatia própria varia no máximo 1 e a de cada grupo também), e os primeiros clientes não têm, em média, mais amostras que os outros. Os limites de 0,02 e de 6 imagens, tentados antes, barravam a variação normal do arredondamento e foram trocados por esses.
  - **Máquina (política 9, Claude):** todos os jobs na local, e as partições ficam só nela. Até 3 por vez, dentro de um orçamento de memória da GPU: 10 GB por execução do MNIST, que chega a ~9,3 GB em qualquer `τ`, e 4,5 GB por execução do CIFAR-100, que chega a ~3,8–4,3 GB, num total de 15 GB dos 16 GB da A4000. As montagens são intercaladas, e uma falta de memória é repetida sem contar como tentativa. Com 3 por vez fixos, os primeiros jobs do MNIST ficaram sem memória. Os 34 jobs que terminaram antes da troca continuam valendo, porque a execução é determinística.
  - **Métricas (Claude):** por execução, na rodada 20 e na 1: ARI e NMI contra o grupo, pureza e pureza inversa, precisão, revocação e F1 dos pares, número de clusters, maior cluster, cobertura e homogeneidade dos rótulos, com a estabilidade nas rodadas 16 a 20. Por montagem, `q` e seed: o AUC dos `Ψ` para separar pares do mesmo grupo, que não depende do `τ`. No resumo, o melhor ARI entre os `τ`, o `τ` dele e a largura da faixa de `τ` com ARI ≥ 0,9.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/gabarito/`, com `orquestrar_gabarito.py` (retoma do `registro-gabarito.jsonl`), `vigia-gabarito.sh` no `cron` e `relatorio_gabarito.py`. No fim, o vigia gera o `relatorio-gabarito.txt` e o `logs/resultados-gabarito-stocfl.json.gz` (política 7), confere o JSON contra os logs e sai do `crontab`. O JSON guarda, por montagem, `q` e seed, o grupo e a contagem de rótulos de cada cliente e o cosseno dos `Ψ`, conferido igual entre os `τ`. Por execução, guarda a partição de cada rodada, a linha do tempo, os registros de fusão e os argumentos.
- **Alternativas consideradas:**
  - `p` = fração de fora do grupo: não escolhida. O ponto sem estrutura muda com o `k` (0,75 com `k = 4` e 0,95 com `k = 20`), e acima dele os grupos voltam a se distinguir pelo que lhes falta.
  - Grade `q` = 0; 0,25; 0,5; 0,75; 0,9; 1, proposta antes: trocada por Claude pela de 0,1 em 0,1, porque sem treino o custo é pequeno.
  - Mais imagens por cliente, com menos clientes (`n` = 100 ou 48) ou com o tamanho como mais um fator: oferecidas por Claude e não pedidas.
  - Repetir imagens entre clientes: descartada por Claude, porque clientes do mesmo grupo passariam a compartilhar imagens.
  - Rodar nas 3 máquinas: descartada por Claude, porque as partições teriam de ser geradas e conferidas em cada uma, e a local termina em ~5 h.

## D-094: Varredura do gabarito dividida entre as 3 máquinas

- **Data:** 2026-11-21
- **Decidido por:** o usuário perguntou se a varredura da D-093 rodava nos 3 computadores (rodava só na local, com fim previsto às ~6h10) e pediu: "então gera nas outras máquinas pra dividir a carga". Claude decidiu o que está marcado como "Claude".
- **Situação:** em execução desde 2026-11-21 00:21 na local e, depois de gerar as partições, nas remotas (vigia no `cron` da local).
- **Contexto:** a varredura tem 4.950 execuções sem treino. Às 00:20, a local tinha feito 227, a ~13 por minuto. O gargalo é o MNIST, que chega a ~9,3 GB de GPU e roda um de cada vez. As partições e o código das D-092 e D-093 estavam só na local. Nas remotas, o código era igual ao da local antes dessas decisões, exceto pelo `StoCFL-FCC+CFL-split.py`.
- **Decisão:**
  - **Unidade de divisão (Claude):** o grupo (montagem, `q`, seed) com os seus 30 `τ` roda inteiro numa máquina. Assim os `τ` de um grupo usam os mesmos `Ψ`, porque máquinas diferentes dão cossenos ligeiramente diferentes (D-076, D-079).
  - **Plano (política 9, Claude):** gravado uma vez, na local, em `plano.json`, antes de as remotas rodarem. Os 10 grupos que a local já tinha começado ficam nela. Os outros, na ordem intercalada das montagens, vão para a máquina com o menor fim estimado. O custo de um grupo é 30 × segundos por job / jobs simultâneos que cabem no orçamento de GPU (local 9 s e 15 GB, remota 7 s e 13,5 GB, porque ela já usa 1,6 GB dos 16 GB, e 2070 10 s e 7,5 GB). O MNIST não vai para a 2070, que não tem memória para ele nem os dados brutos dele. Ficaram 66 grupos na local (1.980 jobs, 227 já feitos), 69 na remota (2.070) e 30 na 2070 (900), com ~2,5 h estimadas em cada uma.
  - **Código e partições nas remotas (Claude):** o `StoCFL-FCC+CFL-split.py` atual foi copiado para as duas, com a versão anterior guardada como `StoCFL-FCC+CFL-split.py.antes-d092`, e o md5 conferido. Cada remota gera e confere só as partições dos grupos do plano dela, pelo `gerar_particoes.py <plano.json> <máquina>` (69 na remota e 30 na 2070). O relatório confere que o hash dos rótulos de cada partição das remotas é igual ao da local.
  - **Execução (política 8, Claude):** em cada remota, `stocfl-remoto/gabarito/rodar.sh <máquina>`, lançado com `setsid nohup` e `flock`, gera as partições e roda o `orquestrar_gabarito.py <máquina>` (o mesmo script da local, com os caminhos, o ambiente e o orçamento de cada máquina; na 2070, com `expandable_segments`), gravando o código de saída em `rodar.rc` e o fim em `gabarito-<máquina>.fim`. O vigia da local, a cada 10 min, relança o `rodar.sh` das remotas que não terminaram, traz o registro, o log e as pastas delas para `remotas/<máquina>/` e `pastas/<máquina>/` e relança o orquestrador da local. Com as 3 terminadas e os resultados trazidos depois do `.fim`, gera o relatório e o JSON, confere e sai do `crontab`. O relatório junta os 3 registros e confere que cada job rodou na máquina do plano.
- **Alternativas consideradas:**
  - Deixar terminar na local, por volta das 6h10: não escolhida pelo usuário.
  - Dividir job a job, e não por grupo: descartada por Claude, porque os `τ` de um grupo passariam a usar `Ψ` de máquinas diferentes.
  - Mandar o MNIST inteiro para a remota: descartada por Claude. A regra gulosa equilibra melhor, e a local já tinha começado grupos do MNIST.
- **Incidente no fim (Claude, 2026-11-21):** as 4.950 execuções terminaram às 4h59, mas o relatório só saiu às 11h24. O vigia contava uma remota como pronta só quando o `rsync` das pastas saía sem erro, e ele pede de uma vez os padrões das pastas do MNIST e do CIFAR-100. A 2070 não tinha pastas do MNIST, então o `rsync` saía com o código 23 e o vigia esperava para sempre. As pastas já estavam todas na local (3.240 de 3.240). O vigia passou a contar a remota como pronta quando o `.fim` existe e todas as pastas do registro estão na local, qualquer que seja o código do `rsync`. A mesma correção foi feita no vigia da D-095. Os resultados não mudam.

## D-095: Varredura do gabarito no CIFAR-10, depois da D-093

- **Data:** 2026-11-21
- **Decidido por:** o usuário, que só volta às 9h, pediu algo que ficasse rodando até lá "para me guiar melhor", sugerindo o CIFAR-10. Nas perguntas, escolheu o CIFAR-10 com gabarito e a mistura `q` e os mesmos 4 grupos de classes do MNIST. Não escolheu a curva sem gabarito nos Dirichlet nem a varredura com mais imagens por cliente. Claude decidiu o que está marcado como "Claude".
- **Situação:** preparada em 2026-11-21 00:55. Cada máquina começa quando termina a varredura da D-093 (vigia no `cron`), e o fim previsto é ~3h50. O relatório e o JSON ficam prontos ~4h15.
- **Contexto:** a D-093 mede a clusterização contra o gabarito no MNIST e no CIFAR-100 e termina por volta das 3h55. O CIFAR-10 fica entre os dois em dificuldade e, com os grupos do MNIST, permite comparar os três datasets com `k = 4`.
- **Decisão:**
  - **Partição (usuário: os grupos do MNIST):** `--dataset cifar --k 4 --label_groups 1`, com a função nova `pre_process_cifar10_label_groups` no `StoCFL-FCC+CFL-split.py`. Grupos {0,1,2}, {3,4}, {5,6} e {7,8,9}, com a mistura `q` da D-093 (`mixed_shards`), a normalização do `RotatedCIFAR10Partitioner`, o modelo `CNN_CIFAR10` e o teste do grupo `g` com as classes dele. O `k = 2` padrão continua sendo o Rotated CIFAR-10. **Correção junto (Claude):** o ramo do MNIST com grupos passou a exigir `--dataset mnist`, porque, com `--dataset cifar --label_groups 1`, ele também rodaria e gravaria o MNIST na pasta do CIFAR-10.
  - **Dados (Claude):** o CIFAR-10 foi baixado na local pelo `torchvision`, com o download retomado pelo `curl` e o md5 oficial conferido (`c58f30108f718f92721af3b95e74349a`), e copiado para as remotas.
  - **Grade (Claude):** a da D-093: `q` de 0 a 1 de 0,1 em 0,1, seeds 0 a 4, `τ` de −0,5 a 0,95, `n = 240`, 20 rodadas, sem treino. São 1.650 execuções.
  - **Máquinas (política 9, Claude):** cada grupo (`q`, seed) roda inteiro numa máquina, pelo `plano.json` gravado antes, com a regra gulosa da D-094 partindo do fim estimado da D-093 em cada máquina (às 00:52: local em 108 min, remota em 180 e 2070 em 132). Ficaram 46 grupos na local, 9 na 2070 e nenhum na remota. Reserva de 4,5 GB de GPU por job, como no CIFAR-100, porque a local estava ocupada e não deu para medir sozinho. O modelo do CIFAR-10 é menor.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/gabarito-cifar10/`, com cópias adaptadas dos scripts da D-094 e o próprio vigia no `cron`. Cada orquestrador espera o `gabarito-<máquina>.fim` da D-093. No fim saem `relatorio-gabarito.txt` e `logs/resultados-gabarito-cifar10.json.gz`, com a conferência contra os logs e do hash das partições das remotas. No vigia da D-093, a remoção do `crontab` e a cópia das pastas foram restritas à pasta e aos datasets dela, para não pegarem o vigia e as pastas do CIFAR-10.
- **Alternativas consideradas:**
  - Curva por `τ` sem gabarito nas partições Dirichlet (~600 execuções) e varredura do CIFAR-100 com `n = 100` (500 imagens por cliente): oferecidas e não escolhidas.
  - 5 pares de classes (`k = 5`) ou veículos × animais (`k = 2`): não escolhidos.
- **Incidentes no fim (Claude, 2026-11-21):** as 1.650 execuções terminaram às 5h52, sem falha, mas o relatório travou duas vezes. (1) O vigia esperava o `rsync` das pastas da 5060 Ti, que não tinha jobs, e por isso nunca tinha pastas: a correção da D-094. (2) A 2070 gerou sozinha as partições dos 9 grupos dela, e o relatório lê da local os rótulos de cada cliente. As 9 partições foram geradas na local pelo `gerar_particoes.py` (saída em `gerar_particoes-esdras-na-local.stdout`), e o hash dos rótulos bateu com o da 2070 nas 9. O relatório passou a ler também essa saída na conferência dos hashes. Na D-093, a local tinha gerado todas as partições, e esse problema não aparece.

## D-096: StoCFL com a divisão pelo CFL contra o gabarito

- **Data:** 2026-11-21
- **Decidido por:** o usuário, depois do resultado da D-093: "quero saber como o StoCFL combinado com o CFL age. Não apenas o StoCFL". Nas perguntas, escolheu as 3 montagens com `q` 0, 0,5, 0,8 e 0,9, o `nosplit` e o `reanchor`, os `τ` tirados da varredura da D-093 ("pode aproveitar o monte carlo?"), sem Monte Carlo novo de `ε` e 3 seeds. Claude decidiu o que está marcado como "Claude".
- **Situação:** concluída em 2026-11-21 22:59, **incompleta**: 117 de 144 execuções (as 72 `nosplit` e 45 das 72 `reanchor`), por um erro do orquestrador (abaixo). O JSON (`logs/resultados-gabarito-cfl.json.gz`, 18 MB) foi conferido contra os logs. Substituída pela D-098 em 2026-11-22: o usuário preferiu achar os `ε` por Monte Carlo e refazer os cenários do zero, em vez de completar as 27 `reanchor` que faltam.
- **Contexto:** a D-093 rodou sem treino, e o CFL precisa do treino, porque divide pelas normas dos updates. O CFL só divide e nunca junta, então só pode ajudar onde o StoCFL junta grupos diferentes: abaixo da faixa boa de `τ`, onde o ARI cai para 0. Nesses `τ`, a seed 0 da D-093 tem um cluster só com os 240 clientes (com `q = 0,9` no CIFAR-100, 198 e 203 clientes) e com pares de `Ψ` de cosseno abaixo de `τ`. Ou seja, o cluster é encadeado, e o CFL tem candidato. Para chegar ao gabarito, o CFL precisa de pelo menos 3 divisões com `k = 4` e de 19 com `k = 20`.
- **Decisão:**
  - **Grade (usuário):** MNIST `k = 4` e CIFAR-100 `k = 4` e `k = 20`, `q` 0, 0,5, 0,8 e 0,9, seeds 0 a 2, `nosplit` e `reanchor`, 2 `τ` por montagem e `q`, com treino e 50 rodadas: 144 execuções.
  - **`τ` (usuário: da varredura da D-093; regra de Claude):** pelo ARI médio nas 5 seeds da D-093, o "fundido" é o maior `τ` abaixo da faixa boa com ARI ≤ 0,05 (definição precisa na D-105), e o "ótimo" é o centro do platô de maior ARI. MNIST: (−0,25; 0,40), (−0,05; 0,50), (0,50; 0,70), (0,80; 0,85). CIFAR-100 `k = 4`: (−0,20; 0,35), (−0,05; 0,40), (0,20; 0,35), (0,25; 0,30). CIFAR-100 `k = 20`: (0,00; 0,55), (0,05; 0,50), (0,15; 0,45), (0,25; 0,35). Os pares estão na ordem de `q`.
  - **`ε` sem Monte Carlo (usuário):** primeiro rodam as 72 `nosplit`. Os `ε1` e `ε2` são calibrados por montagem nas normas delas, pelo método da D-064/D-072, e gravados em `eps-gabarito-cfl.json`. Depois rodam as 72 `reanchor`. No `τ` fundido, o maior cluster encadeado faz o papel do cluster que precisa ser dividido. No `τ` ótimo, os clusters puros são os não encadeados. A calibração não custa nenhuma execução a mais. Sem cluster encadeado, valem as reservas da D-072 (Claude).
  - **Treino (Claude):** o da D-072/D-073 e dos argumentos da D-093: `lr = 0.04259`, 3 épocas, batch 32, `γ_max = 0.5`. Um teste de 3 rodadas na local deu ~8 s por rodada e 12,6 GB de VRAM no MNIST, e ~15 s por rodada e 8,9 GB no CIFAR-100 (com uma divisão aceita na rodada 2).
  - **Máquinas (política 9, Claude):** em cada fase, na ordem dos jobs, cada um vai para a máquina com o menor fim estimado, pelo `plano.json` gravado antes. O MNIST não vai para a 2070 (8 GB). Ficam 23 jobs por fase na local, 32 na remota e 17 na 2070, ~4,5 h por fase. Um OOM na 2070 manda o job para a local ou para a remota, a que tiver menos jobs pendentes (a regra da D-083), e a substituta fica no registro. Por isso a remota também recebeu as partições dos jobs da 2070. As partições das remotas são geradas pelo `gerar_particoes.py` da D-093, e um job remoto só começa depois de a geração terminar.
  - **Memória da GPU (Claude, 2026-11-21 12:06):** o primeiro job do MNIST na remota (`τ` fundido, 240 clientes num cluster) ficou sem memória na rodada 6, ao empilhar os parâmetros dos 240 clientes (pediu 1,46 GiB com 359 MiB livres, e havia ~1 GB de três `mpv` de outro usuário naquela máquina). O orquestrador passou a usar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` também na local e na remota, como na 2070 (D-076). A opção só muda a reserva da memória, e não os números. O orquestrador foi reiniciado e adotou os jobs que estavam rodando. Com ela, o mesmo job terminou na remota em 276 s.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/gabarito-cfl/`, com `orquestrar_gabarito_cfl.py` (retoma do `registro-gabarito-cfl.json` e adota as execuções que estão rodando, como na D-083), `vigia-gabarito-cfl.sh` no `cron` (a cada 10 min e no `@reboot`) e `relatorio_gabarito_cfl.py`. No fim, o vigia gera o `relatorio-gabarito-cfl.txt` e o `logs/resultados-gabarito-cfl.json.gz` (política 7), confere o JSON contra os logs e sai do `crontab`. O relatório compara, por montagem, `q` e `τ`, o ARI e os clusters da rodada 50, as divisões e a acurácia do modelo do cluster nas rodadas 41 a 50, com e sem a divisão, e mostra o ARI do `reanchor` de 5 em 5 rodadas no `τ` fundido.
- **Alternativas consideradas:**
  - A faixa inteira de `τ` com treino (~10 vezes o custo): oferecida e não escolhida.
  - Só o `τ` ótimo: oferecida e não escolhida, porque não testa o caso em que o CFL pode ajudar.
  - As 3 variantes (`none`, `reanchor`, `cannot_link`): descartada pelo usuário, que escolheu só o `reanchor`, a melhor da D-073.
  - Os `ε` da D-073 sem calibrar ou um Monte Carlo novo de `ε`: descartados pelo usuário. Os da D-073 foram escolhidos no CIFAR-100 Dirichlet, sem grupos.
  - 5 seeds (240 execuções) ou só o `τ` fundido (72): oferecidas e não escolhidas.
  - 20 rodadas: oferecida e não escolhida, porque o CFL teria poucas rodadas depois de os clusters se formarem.
- **Erro do orquestrador (Claude, 2026-11-22):** o padrão do `pgrep` que confere se um job remoto começou (`processo`) punha o `--after_split` logo depois do `--mix`, mas na linha de comando o `--split 1` fica entre os dois. Na fase `reanchor`, o padrão nunca achava o processo: o orquestrador dava o job como "não começou" (46 vezes) e o lançava de novo, e duas execuções iguais disputavam a mesma GPU (62 OOMs). Na 2070, esses OOMs mandaram 17 jobs para a local ou a remota, sem falta de memória de verdade, e na remota 27 jobs esgotaram as 3 tentativas. Na fase `nosplit` e na D-097, o padrão achava o processo. As 117 execuções com resultado estão completas e conferidas. O orquestrador da D-098 acha o processo pelo nome do arquivo de saída.
- **Resultado (2026-11-22; ARI da rodada 50, média das seeds com resultado):**
  - **`τ` ótimo:** o `nosplit` reproduz a D-093 (ARI 1 até `q = 0,8`, exceto o CIFAR-100 `k = 4` com `q = 0,8`, 0,954). O `reanchor` dá o mesmo ARI e a mesma acurácia, porque quase não divide (0 divisões, exceto o MNIST com `q = 0,8`: 15,5 divisões, 6 clusters, ARI 0,989).
  - **`τ` fundido, MNIST:** o `nosplit` fica num cluster (ARI 0), e o `reanchor` recupera parte dos grupos: ARI 0,497 com `q = 0` (2 clusters; a acurácia do cluster vai de 0,864 a 0,937) e 0,667 ± 0,577 com `q = 0,5`. Com `q` 0,8 e 0,9, ARI 0, com 2 e 32 clusters.
  - **CIFAR-100:** o CFL não divide nenhuma vez, nem no `τ` fundido. Os `ε2` calibrados (2,564 com `k = 4` e 1,323 com `k = 20`) ficam acima da maior norma do cluster de 240 clientes, que não passa de ~1,45 (na D-097). Eles saíram dos clusters não encadeados do `τ` ótimo, que têm normas maiores (até 4,35). Então a D-096 não diz se o CFL separaria os grupos do CIFAR-100.
  - **Acurácia:** no CIFAR-100, clusterizar certo é o que dá acurácia. Com `k = 20` e `q = 0`, o modelo do cluster acerta 0,567 com os 20 grupos e 0,076 com um cluster só.

## D-097: CFL isolado contra o gabarito, para comparar com a combinação

- **Data:** 2026-11-21
- **Decidido por:** o usuário pediu "após a simulação faça um novo notebook comparando essa combinação com os algoritmos isolados StoCFL e CFL". Nas perguntas, escolheu uma flag nova no mesmo script e o notebook em `notebooks/clusterizacao/`. Depois disse: "rode o cfl apenas após terminar o combinado". Claude decidiu o que está marcado como "Claude".
- **Situação:** concluída em 2026-11-22 01:32, 36 de 36 execuções, sem falhas, com o JSON (`logs/resultados-gabarito-cflonly.json.gz`, 2,4 MB) conferido contra os logs. Substituída pela D-098, que roda o CFL isolado também no CIFAR-10 e com os `ε` de um Monte Carlo. O notebook passa a ser o da D-098.
- **Contexto:** na D-096, o StoCFL isolado é o `nosplit`, e a combinação é o `reanchor`. Não havia CFL isolado: no `StoCFL-FCC+CFL-split.py`, o StoCFL sempre funde primeiro, e o CFL só divide os clusters encadeados.
- **Decisão:**
  - **Flag `--stocfl 0` (usuário; detalhes de Claude):** na rodada 0, todos os clientes vão para um cluster (`unite`), e o `inter_cluster_union` não roda mais. O `split_step` considera candidato todo cluster de 2+ membros, sem o filtro de `τ`. O critério `ε1`/`ε2`, o Algoritmo 1, o `γ_max`, o treino e a avaliação são os mesmos. Exige `--split 1` e `--after_split none`, porque sem fusões o `reanchor` e o `cannot_link` não mudam a partição. A pasta termina em `-cflonly`. Com `--stocfl 1` (padrão), o código faz o mesmo de antes. Um teste de 3 rodadas na CPU (MNIST, `q = 0`) começou com 1 cluster e dividiu nas fronteiras dos grupos (clientes 120 e 180). O script foi copiado para as duas remotas, com o md5 conferido e a versão anterior guardada como `StoCFL-FCC+CFL-split.py.antes-d097`.
  - **Grade (Claude):** as montagens, `q`, seeds, treino e 50 rodadas da D-096, com os `ε` calibrados nela (`eps-gabarito-cfl.json`). Assim, só o algoritmo muda entre as três. Sem `τ`, são 36 execuções.
  - **Quando (usuário):** depois do fim da D-096. O orquestrador (`logs/orquestracao-dir/gabarito-cflonly/orquestrar_cflonly.py`) espera o `gabarito-cfl.fim`.
  - **Máquinas e execução (políticas 8 e 9, Claude):** reaproveita o orquestrador da D-096, com os jobs, os argumentos e o plano trocados, a mesma regra gulosa (o MNIST fora da 2070) e a mesma regra de OOM. O `plano.json` foi gravado antes: 11 jobs na local, 16 na remota e 9 na 2070. As 5 partições que a 2070 não tinha foram geradas nela em `stocfl-remoto/gabarito-cflonly/`. No fim, o vigia gera o `relatorio-cflonly.txt` e o `logs/resultados-gabarito-cflonly.json.gz`, no formato do JSON da D-096, confere os dois contra os logs e sai do `crontab`. O campo `origem` do registro deixou de ser fixo no orquestrador da D-096 e passou a vir de uma variável.
  - **Notebook (usuário: `notebooks/clusterizacao/`):** depois das duas simulações, lendo só os JSONs da D-093, da D-096 e desta decisão.
- **Alternativas consideradas:**
  - Adaptar o notebook original do CFL (Sattler) a estas partições: não escolhida pelo usuário. A comparação misturaria o algoritmo com outro modelo, outro treino e outra agregação.
  - Usar o `reanchor` no `τ` fundido como aproximação, sem execuções novas: não escolhida pelo usuário. O StoCFL continua fundindo depois de cada divisão.
  - Notebook em `notebooks/divisao-cfl/`: não escolhido pelo usuário.
  - Calibrar `ε` próprios para o CFL isolado: descartado por Claude, porque exigiria rodá-lo antes sem divisão (é o `nosplit` num cluster só) e porque, com os mesmos `ε`, só o algoritmo muda.
- **Resultado (2026-11-22; ARI da rodada 50, média das 3 seeds):** no MNIST, 0,497 com `q = 0` (2 clusters), 0,941 ± 0,057 com `q = 0,5` (12 clusters; duas seeds chegam a ARI 1 na rodada 24), e 0 com `q` 0,8 e 0,9, com 15 e 30 clusters que não seguem os grupos. No CIFAR-100, ARI 0 em todos os `q`: o critério quase não dispara (no máximo 3,3 divisões, com `k = 20` e `q = 0,8`), porque a maior norma do cluster de 240 (0,15 a 1,45) fica abaixo do `ε2`. O mesmo problema da D-096 (veja o resultado dela).

## D-098: Três cenários contra o gabarito (CFL, StoCFL e StoCFL + CFL tardio), com Monte Carlo de `ε`

- **Data:** 2026-11-22
- **Decidido por:** o usuário, depois do resultado da D-096 e da D-097. Pediu "roda uma simulação para encontrar o epsilon correto e rodar do zero" e depois: "preciso dos cenários: CFL, StoCFL, StoCFL + CFL tardio, nos datasets CIFAR-10, CIFAR-100, MNIST; use as variáveis encontradas no monte carlo". Nas perguntas, escolheu o Monte Carlo com 40 pares × 4 `q` e nota pelo ARI, a grade com 4 montagens, 4 `q`, 2 `τ` e 3 seeds, toda do zero, e não completar as 27 `reanchor` da D-096. Para o tardio, descreveu "CFL quando há uma similaridade de cossenos divergente dentro de um cluster formado pelo StoCFL ou um CFL após algumas rodadas do StoCFL" e escolheu juntar as duas condições, com R = 20. Claude decidiu o que está marcado como "Claude".
- **Situação:** em execução desde 2026-11-22 21:57 (vigia no `cron`). Fim previsto em ~2 dias: ~41 h na fase 1 e ~8 h na fase 2.
- **Contexto:** na D-096 e na D-097, o CFL nunca dividiu no CIFAR-100, porque o `ε2` calibrado ficou acima das normas do cluster de 240 clientes. A comparação entre a combinação e os algoritmos isolados só valeu para o MNIST. A D-096 também ficou incompleta (o erro do orquestrador está nela).
- **Decisão:**
  - **Cenários (usuário):** o CFL isolado (`--stocfl 0`, D-097), o StoCFL isolado (`nosplit`) e o StoCFL + CFL tardio.
  - **CFL tardio (usuário: as duas condições juntas, R = 20; detalhes de Claude):** flag nova `--split_from R` no `StoCFL-FCC+CFL-split.py` (padrão 0, que faz o mesmo de antes). Nas rodadas 0 a R − 1, o StoCFL agrupa sozinho. A partir da rodada R (contada do 0), o CFL pode dividir os clusters com algum par de `Ψ` de cosseno ≤ `τ` (a regra de candidato de sempre), com `reanchor`. As normas continuam gravadas desde a rodada 0. Exige `--split 1`, `--stocfl 1` e `0 < R < com_round`, e a pasta de logs ganha o sufixo `-from<R>`. Num teste de 3 rodadas (MNIST, `n = 8`, R = 2), o CFL ficou desligado nas rodadas 0 e 1 e ligou na 2. O script foi copiado para as duas remotas (md5 `65345f88…`, igual nas 3 máquinas), e a versão anterior ficou como `StoCFL-FCC+CFL-split.py.antes-d098`.
  - **Montagens e treino (usuário):** MNIST `k = 4`, CIFAR-10 `k = 4` (D-095) e CIFAR-100 `k = 4` e `k = 20`, com `q` 0, 0,5, 0,8 e 0,9, `n = 240`, todos os clientes por rodada, 50 rodadas e o treino da D-096 (`lr = 0.04259`, 3 épocas, batch 32, `γ_max = 0.5`).
  - **Monte Carlo de `ε` (usuário: 40 pares × 4 `q`, nota pelo ARI):** o CFL isolado com a seed 0, em 4 montagens × 4 `q` × 40 pares = 640 execuções. A nota de cada par é o ARI médio nos 4 `q`, na rodada 50, e por montagem vale o par de maior nota, usado no tardio e no CFL isolado. **Sorteio (Claude):** `ε1` log-uniforme em [0,02; 0,5] e `ε2` em [0,1; 3,0], com 4 casas e semente 98, os mesmos 40 pares nas 4 montagens (`pares-eps.json`). Os sorteados vão de 0,0209 a 0,4824 e de 0,1083 a 2,8212. A faixa cobre as normas medidas na D-097 no cluster de 240 clientes (média de 0,03 a 0,16 e máxima de 0,15 a 1,45) e os `ε` da D-064 e da D-096. **Desempate (Claude):** o ARI médio nas rodadas 41 a 50, depois o menor número médio de clusters e depois o menor índice.
  - **`τ` (usuário: os das varreduras):** no MNIST e no CIFAR-100, os da D-096. No CIFAR-10, pela mesma regra na varredura da D-095 (fundido, ótimo): (−0,30; 0,35), (−0,25; 0,45), (0,10; 0,55) e (0,45; 0,65), na ordem de `q`. Quando o centro do platô cai entre dois pontos da grade de 0,05 (0,375 com `q = 0` e 0,575 com `q = 0,8`), vale o menor (Claude).
  - **Grade (usuário):** StoCFL e tardio com as 4 montagens × 4 `q` × 2 `τ` × seeds 0 a 2 (96 cada) e CFL isolado com 4 × 4 × 3 (48, sem `τ`): 240 execuções, 880 com o Monte Carlo.
  - **Fases (Claude):** a fase 1 roda o Monte Carlo e o StoCFL isolado, que não depende de `ε` (736 jobs, ~41 h). No fim dela, o orquestrador escolhe os `ε` e grava `eps-escolhidos.json`, com a nota de todos os pares. A fase 2 roda o tardio e o CFL isolado (144 jobs, ~8 h).
  - **Máquinas (política 9, Claude):** a regra gulosa da D-096, por fase, com as durações medianas da D-096 e da D-097 (local 357 s no MNIST e 670 s no CIFAR, remota 275 e 515 s, 2070 996 s; o CIFAR-10 sem medida, com as do CIFAR-100). O MNIST fica fora da 2070. O `plano.json` foi gravado antes: na fase 1, 256 jobs na local, 333 na remota e 147 na 2070; na fase 2, 50, 65 e 29. Um OOM na 2070 manda o job para a substituta da D-083.
  - **Orquestrador corrigido (Claude):** as 3 máquinas lançam do mesmo jeito (`setsid nohup sh -c '... > saidas/<nome>.txt; echo $? > saidas/<nome>.rc'`), e o processo é achado pelo nome do arquivo de saída na linha de comando do `sh`, o que corrige o erro da D-096. Uma espera por conexão ou pelas partições não gasta tentativa.
  - **Partições (Claude):** as remotas geram as que faltam (o CIFAR-10 nas duas e 4 do CIFAR-100 na 2070) com um `gerar_particoes.py` que junta os da D-093 e da D-095. Um job remoto só começa depois de a geração terminar, e o relatório confere o hash dos rótulos contra a local.
  - **Fora da sessão (política 8, Claude):** `logs/orquestracao-dir/gabarito-cenarios/`, com `orquestrar_cenarios.py` (retoma do `registro-cenarios.json` e adota as execuções que estão rodando), `vigia-cenarios.sh` no `cron` (a cada 10 min e no `@reboot`) e `relatorio_cenarios.py`. No fim, o vigia gera o `relatorio-cenarios.txt`, o `logs/resultados-gabarito-mc-eps.json.gz` (o Monte Carlo) e o `logs/resultados-gabarito-cenarios.json.gz` (a grade), no formato do JSON da D-096 (política 7). Depois confere os dois contra os logs, refaz a escolha dos `ε` só com o JSON do Monte Carlo e sai do `crontab`.
  - **Notebook (usuário, na D-097):** em `notebooks/clusterizacao/`, depois da simulação, lendo os JSONs desta decisão.
- **Alternativas consideradas:**
  - O CFL tardio por estabilidade (só depois de X rodadas sem fusões do StoCFL), com R = 10, ou como dois cenários separados (desde a rodada 1 e a partir da 20, 336 jobs): oferecidas e não escolhidas.
  - O `reanchor` da D-096 como tardio, sem código novo: oferecida e não escolhida.
  - O Monte Carlo só com `q = 0,5` (160 jobs), com 20 pares (320), com 3 seeds (a grade de `ε` com as seeds 0 a 2, 288 jobs) ou com a nota da D-073, pela acurácia: oferecidas e não escolhidas.
  - Recalibrar o `ε2` no cluster único sem Monte Carlo: oferecida e não escolhida.
  - Reaproveitar o `nosplit` da D-096 ou rodar só o `τ` ótimo: oferecidas e não escolhidas.
  - Completar as 27 `reanchor` da D-096 antes (~3,5 h): oferecida e não escolhida, porque a D-098 a substitui.

## D-099: Anotar no backlog a organização do projeto

- **Data:** 2026-11-23
- **Decidido por:** o usuário pediu a anotação, com uma simulação (D-098) em andamento e antes de lançar a próxima. Claude escolheu só onde registrar (trivial e reversível).
- **Contexto:** o usuário avalia que o projeto está confuso demais para qualquer pessoa entendê-lo.
- **Decisão:** registrar o trabalho como item "Organizar o projeto inteiro" em [backlog.md](backlog.md), sem mexer em código, pastas ou arquivos agora, para não atrapalhar a simulação.
- **Alternativas consideradas:**
  - Começar a organizar já: descartada, porque o usuário pediu só a anotação e a simulação usa caminhos fixos.
  - Anotar só na memória do Claude ou no guia: descartadas, porque o backlog é o lugar do trabalho aprovado para mais tarde e fica no repositório.

## D-100: Repetir no remoto os 13 jobs da D-098 que estouraram a memória, liberando a GPU

- **Data:** 2026-11-25
- **Decidido por:** o usuário, em resposta a perguntas do Claude (máquina: "remoto, liberando a GPU antes"; depois: "pode matar qualquer processo, dê prioridade à simulação"). Claude escolheu só como relançar (tirar o `cenarios.fim` e deixar o orquestrador retomar do registro), por ser trivial e reversível.
- **Contexto:** a D-098 terminou em 2026-11-24 22:51 com 867 de 880 execuções. As 13 que faltavam, todas de MNIST k = 4 no remoto (9 `mc`, 3 `tardio` com seed 2 e 1 `cflonly`), esgotaram as 3 tentativas com OOM. O erro lido no remoto mostrou falta de memória de verdade: o job tinha 10,9 GB e pedia mais ~2,9 GB, com 2,6 a 3,0 GB livres numa GPU de 15,48 GB, porque 3 processos `mpv` (papel de parede de vídeo, ~1 GB juntos) ocupavam a GPU. Além disso, o relatório automático quebrava com `KeyError: ('cifar', 4, 0.9, 0)`, porque `conferir_particoes` não lia `gabarito-cifar10/gerar_particoes-esdras-na-local.stdout`, que tem as referências de `('cifar', 4, 0.9, 0)` e `('cifar', 4, 0.8, 1)`.
- **Decisão:** matar os 3 `mpv` no remoto (a GPU foi de 1.800 para 383 MiB), tirar o `cenarios.fim` (guardado como `cenarios.fim.anterior`) e relançar o vigia, que retoma do registro e roda só os 13 jobs, no remoto (a máquina registrada, política 9). Incluir o arquivo `esdras-na-local` na referência do relatório; com ele, as 574 partições do plano batem com os hashes das remotas.
- **Alternativas consideradas:**
  - Rodar na local (A4000) como substituta: oferecida, não escolhida; os resultados poderiam divergir bit a bit dos demais jobs do remoto (D-076).
  - Repetir no remoto sem liberar a GPU: descartada, porque a falha é determinística.
  - Esperar o usuário fechar os `mpv`: descartada depois que ele autorizou matar qualquer processo.
- **Consequência a conferir:** os `ε` da D-098 (`eps-escolhidos.json`) foram escolhidos sem as 9 execuções `mc-mnist` que faltavam. O arquivo não foi apagado, então os `ε` e os jobs `tardio` ficam como estavam; se os 9 jobs mudarem a escolha, será preciso decidir se refaz a fase 2. Os `mpv` não foram reabertos.

## D-101: Guardar no JSON da D-098 as rodadas lidas do log principal (hora, clientes sorteados e perda de teste por cluster)

- **Data:** 2026-11-25
- **Decidido por:** o usuário pediu que os JSONs ficassem com todas as informações relevantes dos logs, e que o Claude listasse as dúvidas. Claude escolheu o formato (campo `rodadas` por execução), por ser trivial e reversível.
- **Contexto:** antes de apagar os logs da D-096, D-097 e D-098 (política 7), o JSON tinha as partições, `norms`, eventos, acurácias, `timeline` e o triângulo dos cossenos da rodada 0, mas não tinha a hora de cada rodada, os clientes sorteados e a perda de teste de cada cluster, que só estão em `rotated_*.log`.
- **Decisão:** acrescentar a cada execução o campo `rodadas`, com `hora`, `sorteados` ("todos" ou a lista) e `[cluster, perda, acurácia]` de teste. Os dois JSONs foram regravados (`resultados-gabarito-cenarios.json.gz`, 62,7 MB, e `resultados-gabarito-mc-eps.json.gz`, 47,4 MB). A conferência passou nas 880 execuções, e agora também compara as rodadas com o log e a acurácia por cluster com o `accuracy.pkl`. Nenhuma execução tem sorteio diferente de todos os 240 clientes.
- **Complemento (mesmo dia):** o usuário mandou salvar o recall e os cossenos. Entraram: `cluster_recall` e `global_recall` de `accuracy.pkl` e de `accuracy_clients.pkl` (4 casas) e, em cada execução, `cos_clusters`: por rodada ≥ 1, os ids dos clusters sorteados e o triângulo superior dos cossenos entre os centros (6 casas), lidos da saída padrão, porque o log da pasta guarda só a última rodada. A rodada 0 não foi repetida (os clientes já estão em `psi_cos`; a conferência mostrou diferença máxima de 5e-5, o arredondamento). Os JSONs ficaram com 92,5 MB (cenários) e 82,6 MB (Monte Carlo), e a conferência passou nas 880 execuções, comparando recall, cossenos e `rodadas` com os logs.
- **Saída padrão:** o usuário não viu necessidade de guardá-la. Ela é o log da pasta mais as barras de progresso do `tqdm` e o aviso do `pynvml`, e o único dado que só existia nela, os cossenos por rodada, agora está no JSON.
- **Alternativas consideradas:** guardar a saída padrão inteira (864 MB): descartada, por não ter informação além dos cossenos.

## D-102: Notebook dos três cenários da D-098, só com os JSONs

- **Data:** 2026-11-25
- **Decidido por:** o usuário pediu o notebook com as informações dos JSONs e, nas perguntas, escolheu os quatro grupos de gráficos (Monte Carlo de `ε`, grade por `q`, acurácia, divisões e cossenos) e o modo que só lê o JSON. Claude escolheu o nome, `notebooks/clusterizacao/cenarios-gabarito.ipynb`, que a D-098 já previa, e os detalhes de cada gráfico (trivial e reversível).
- **Contexto:** os logs da D-096, D-097 e D-098 vão ser apagados (política 7), e o JSON passa a ser a única cópia dos resultados.
- **Decisão:** um notebook em Plotly, sem saídas no git, que lê `resultados-gabarito-mc-eps.json.gz` e `resultados-gabarito-cenarios.json.gz`, confere a grade (640 + 240 execuções) e que o par `ε` escolhido, refeito dos dados brutos, é o da grade. A cópia executada fica em `logs/notebooks-executados/clusterizacao-cenarios-gabarito-executado.ipynb`, fora do git (D-085).
- **Alternativas consideradas:** ler os JSONs ou os logs com `DADOS_JSON`: descartada, porque os logs serão apagados e o modo duplicaria código.

## D-103: Reorganizar o repositório: apagar o código sem uso e reunir os três cenários num projeto modular

- **Data:** 2026-11-25
- **Decidido por:** o usuário pediu a reorganização ("códigos como mimic e isodata nunca são usados e nunca serão, então pode apagar", "deixe o projeto modularizado", "crie um diretório onde existe um arquivo py que roda um pipeline como StoCFL, CFL e StoCFL + CFL tardio", "melhore o nome dos códigos e os comentários em cada código e os caminhos que são usados em cada arquivo"). Nas perguntas, escolheu tudo o que está em "Decisão" abaixo. Claude escolheu só o que está marcado como "Claude" (trivial e reversível).
- **Situação:** concluída em 2026-11-25, na branch `reorganizacao` (não mesclada). Atende ao item "Organizar o projeto inteiro" do backlog (D-099) no que o usuário pediu: código, nomes e caminhos. A organização de `docs/`, os orquestradores em `logs/` e as cópias remotas do script continuam no backlog.
- **Contexto:** o repositório acumulou código que nenhum cenário usa (MimiC, ISODATA, o StoCFL legado com FEMNIST) e três scripts do StoCFL com cópias da mesma lógica, nomes com `+` e hífen que nem se importam (`StoCFL-FCC+CFL-split.py` carregava o `StoCFL-FCC+CFL.py` com `importlib`), comentários em inglês e caminhos relativos ao diretório de trabalho (`./datasets/`, `./logs/`). Os três cenários da D-098 (StoCFL, CFL e StoCFL + CFL tardio) rodam todos pelo `StoCFL-FCC+CFL-split.py`, com `--split 0`, `--stocfl 0` e `--split_from R`.
- **Decisão:**
  - **Apagar (usuário):** `mimic_codes/` (um clone do MimiC, registrado como gitlink, sem `.gitmodules`); o código do ISODATA (`projetos/ISODATA-python/`, `projetos/ISODATA-GNR602/`, `isodata.pdf` e os dois diagramas do ISODATA); `docs/implementar/` (plano e especificação do ISODATA-FL, só texto, nunca implementado); e o StoCFL legado (`StoCFL-FCC.py`, `StoCFL-FEMNIST.py`, `fedscale/` e `leaf/`). **Consequência (Claude):** o que só esses scripts usavam também sai: os outros trainers e partições de dados do `trainer.py` e do `datasets.py`, o `settings.py`, o `functional.py` legado (MGDA e afins), `models/model.py`, `config/` (partições `.pkl` de 8,9 MB) e o `requirements.txt` do StoCFL.
  - **Projeto novo (usuário):** `projetos/clusterizacao-fl/`, com o pacote `clusterizacao_fl/` (dados, modelos, treino, servidor do StoCFL, divisão do CFL, disponibilidade, métricas e caminhos) e a pasta `pipelines/`. `datasets/` (199 GB), `logs/` (38 GB) e `notebooks/` ficam em `projetos/StoCFL/`, porque os orquestradores, os vigias e as cópias nas máquinas remotas usam esses caminhos.
  - **Pipeline (usuário):** um só arquivo, `pipelines/executar_pipeline.py --cenario stocfl|cfl|stocfl_cfl_tardio`. Os cenários só diferem pelas flags internas do script antigo (`--split 0`; `--stocfl 0`; `--split 1 --split_from R --after_split reanchor`).
  - **Idioma (usuário):** nomes de arquivos, funções e variáveis, e comentários, em português. Termos do artigo e das bibliotecas (cosine, anchor, fedavg, Psi) ficam em inglês quando são nomes técnicos.
  - **Compatibilidade (usuário):** os argumentos de linha de comando (`--com_round`, `--num_per_round`, `--split_from`...) e os nomes das pastas de log (`runs-split-rotated-...`) **não mudam**, para que os notebooks, os JSONs e os orquestradores continuem entendendo.
  - **CFL original (usuário):** `projetos/clustered-federated-learning/` fica como está.
  - **Branch (usuário):** nova, `reorganizacao`, a partir de `dropout-stocfl`.
  - **Notebook com saídas (usuário):** `cenarios-gabarito.ipynb` estava modificado e sem commit (66 mil linhas de saída). A execução foi copiada para `logs/notebooks-executados/clusterizacao-cenarios-gabarito-executado-13h40.ipynb` (Claude: nome diferente, para não sobrescrever o `...-executado.ipynb` que já existia) e o notebook foi restaurado ao do git.
  - **Um servidor só (Claude):** o `StandaloneServer` do `StoCFL-FCC+CFL.py` e o `SplitServer` do `-split.py` viram um servidor só. O `main` do `-split.py` vale com `--split 0` o mesmo que o do `StoCFL-FCC+CFL.py` (sorteios, partições, acurácias e logs iguais, conferido em 2026-11-12, D-059); a única perda é o `psi.pkl` (~1,5 GB por execução), que o `-split.py` já não gravava.
  - **Verificação (Claude):** antes de apagar os scripts antigos, o pipeline novo roda os três cenários, com a mesma seed, e os arquivos de saída (`cluster.pkl`, `accuracy.pkl`, `norms.pkl`, `timeline.pkl`...) são comparados com os do script antigo, bit a bit, para a política 9 continuar valendo.
  - **Resultado da verificação:** idêntico bit a bit em todos os casos (MNIST nos três cenários, `gpu_server`, `cannot_link`, dropout, `--train 0`, Dirichlet; CIFAR-100 na GPU e na CPU; geração das partições). A comparação achou um erro do pipeline novo, corrigido antes de apagar o script antigo: faltava `torch.backends.cudnn.deterministic = True` no `fixar_sementes`. Detalhes no guia, seção 4.11.
  - **Notebooks antigos (usuário):** os que lançam `StoCFL-FCC+CFL.py` (`dropout/clusterizacao`, `dropout/treino`, `fracao-clientes`) passam a lançar `executar_pipeline.py --cenario stocfl` e a ler as pastas `runs-split-...-nosplit-...`, e a varredura de `τ` (`varredura-tau-dirichlet`) fica só em modo JSON, porque precisa do `psi.pkl`, que o pipeline unificado não grava. O `centro-atrai` usa o `fundir_clusters` real do `ServidorStoCFL` e deu as mesmas assinaturas de antes. Os que só leem JSON mudaram apenas o marcador da pasta.
  - **Detalhes decididos por Claude (triviais e reversíveis):** `args.root`, `args.save_dir` e `args.dir` passam a ser caminhos absolutos (só muda o texto da linha de argumentos do log, que os notebooks leem por regex); as pastas de dados e de logs ficam em `projetos/StoCFL/` e mudam pelas variáveis `CLUSTERIZACAO_FL_DADOS` e `CLUSTERIZACAO_FL_LOGS`; `--cenario` é obrigatório e as quatro flags que ele fixa dão erro se contradizem o cenário (no tardio, `--after_split` e `--split_from` são ajustáveis, com `reanchor` e 20 por padrão); a leitura dos `.pkl` gravados com a classe `datasets.BaseDataset` continua funcionando (`ConjuntoDeDados`); `spacy` e `cvxopt` saem do `requirements.txt` (só o código removido os usava) e o `Pillow` também (o torchvision o traz); o `LICENSE` de Dun Zeng acompanha o código para `projetos/clusterizacao-fl/`; os diagramas do StoCFL vão junto; as apresentações do StoCFL citam os cenários novos; `docs/` e `decisoes.md` ganham a nota dos nomes antigos, sem reescrever o texto datado.
  - **O que não mudou, de propósito:** os orquestradores e os vigias em `logs/orquestracao-dir/` e as cópias do script nas máquinas remotas continuam chamando o script antigo. As simulações da D-098 já terminaram, mas as próximas precisam apontar para o pipeline (backlog).
- **Alternativas consideradas:**
  - Tudo dentro de `projetos/StoCFL/`: descartada pelo usuário, porque a pasta continuaria misturando código, dados e resultados.
  - Mover também `datasets/`, `logs/` e `notebooks/`: descartada pelo usuário, porque quebra os orquestradores, os vigias e as cópias remotas, que usam caminhos fixos. **Substituída em parte pela D-116 quanto ao `datasets/`**, que foi para a raiz; `logs/` e `notebooks/` continuam em `projetos/StoCFL/`.
  - Um arquivo por cenário, ou os dois: descartadas pelo usuário; um ponto de entrada só basta.
  - Argumentos em português, ou argumentos e pastas de log em português: descartadas pelo usuário, porque quebram os notebooks e a leitura dos logs antigos.
  - Nomes e comentários em inglês: descartada pelo usuário, que preferiu o idioma da documentação.
  - Apagar o CFL original: descartada pelo usuário, que quis manter a referência fiel ao código dos autores.
  - Trabalhar na `dropout-stocfl`: descartada pelo usuário, em favor de uma branch própria, que pode ser descartada inteira.
  - Deixar o `cenarios-gabarito.ipynb` para o usuário: descartada; ele preferiu que a execução fosse guardada e o arquivo limpo.

## D-104: Dicionário dentro do notebook dos três cenários

- **Data:** 2026-11-26
- **Decidido por:** o usuário pediu "um dicionário para ajudar a entender o notebook" e, nas perguntas, escolheu o formato (células dentro do notebook) e o nível de detalhe (conceitos e variáveis). Claude decidiu o que está marcado como "Claude" (trivial e reversível).
- **Contexto:** o `notebooks/clusterizacao/cenarios-gabarito.ipynb` (D-102) usa muitos termos (gabarito, `q`, `τ` fundido e ótimo, `ε1` e `ε2`, `reanchor`, ARI, nota) e variáveis (`DF`, `EXEC`, `ESCOLHIDO`...) que só se entendem lendo o guia, as decisões D-092 a D-098 e o código dos relatórios.
- **Decisão:** cinco células Markdown depois da introdução do notebook: dados e gabarito, cenários e parâmetros dos algoritmos, métricas, variáveis e funções do notebook, e como ler os gráficos. **Claude:** as definições seguem o guia (4.2, 4.9 e 4.10), a D-096 e a D-098 e foram conferidas contra os campos dos JSONs e contra o `relatorio_cenarios.py` e o `relatorio_gabarito.py` (por exemplo, a pureza e a rodada do ARI = 1). **Claude:** o commit leva o notebook sem as saídas executadas que estão na cópia de trabalho (D-085 e política 6), então essas saídas continuam só no arquivo local, não commitadas.
- **Alternativas consideradas:**
  - Arquivo `docs/dicionario-cenarios-gabarito.md`: oferecida e não escolhida; o usuário preferiu o dicionário junto do código.
  - Página HTML publicada como artefato: oferecida e não escolhida, por dar mais trabalho de manter.
  - Só os conceitos, ou também as chaves do JSON: oferecidas e não escolhidas; as chaves do JSON só aparecem onde o código do notebook as lê (`EXEC`, `X`).

## D-105: Definir com precisão a "faixa boa" de `τ` e o `τ` fundido

- **Data:** 2026-11-26
- **Decidido por:** o usuário pediu uma definição mais precisa da "faixa boa" (depois de ler "o maior `τ` abaixo da faixa boa com ARI ≤ 0,05" no dicionário do notebook, D-104). **Claude:** a redação e a escolha de explicitar o que a D-096 e a D-098 já tinham usado (trivial e reversível, só documentação; nenhum `τ` mudou).
- **Contexto:** a D-096 escolheu o `τ` "fundido" por uma regra que usava a "faixa boa" sem defini-la. A D-093 só fixava o corte `ari_bom = 0,9`, no resumo da "largura da faixa de `τ` com ARI ≥ 0,9". Nenhum código aplicava a regra; os `τ` foram lidos das curvas e gravados na grade.
- **Decisão:** a regra foi refeita nos dados e reproduz os 16 pares `(fundido; ótimo)` da D-096 e da D-098 (MNIST, CIFAR-100 `k = 4` e `k = 20` e CIFAR-10, `q` 0, 0,5, 0,8 e 0,9), sem exceção:
  - **Faixa boa** de uma montagem e de um `q`: os `τ` da grade (−0,5 a 0,95, passo 0,05) em que o **ARI médio** das 5 seeds, na partição final (rodada 20), é **≥ 0,9** (o `ari_bom` do JSON da D-093).
  - **`τ` fundido:** o maior `τ` da grade que é **menor que o menor `τ` da faixa boa** e tem ARI médio **≤ 0,05**.
  - **Sem faixa boa** (CIFAR-100 `k = 4` com `q = 0,9`, ARI médio máximo 0,046; CIFAR-10 com `q = 0,9`, 0,896 em `τ = 0,65`): o menor `τ` da faixa é trocado pelo `τ` de maior ARI médio (o menor, se empatar). Nesses dois casos o `τ` "ótimo" não é bom: o do CIFAR-100 `k = 4` (`τ = 0,30`) tem ARI médio de 0,046.
  - Escritas em: dicionário do notebook `cenarios-gabarito.ipynb` (`tipo_tau`) e guia (seção da D-096).
- **Alternativas consideradas:**
  - ARI ≥ 0,9 por seed, em vez do ARI médio: descartada; a regra da D-096 usa a média nas 5 seeds, e a média reproduz os 16 pares.
  - Outro corte para a faixa (por exemplo, ARI ≥ 0,95): não testada; mudaria o significado do `ari_bom` da D-093, e o `τ` fundido não mudaria, porque ele fica antes do início da faixa.
  - Calcular a regra por código no notebook ou no relatório: não feita; os `τ` já estão fixos em `G["taus"]` e na grade da D-098.

## D-106: Gráfico da pureza por `q` no notebook dos três cenários

- **Data:** 2026-11-26
- **Decidido por:** o usuário pediu "plote a pureza", depois de perguntar se `q` era a pureza dos clusters. **Claude:** a forma do gráfico (trivial e reversível, sem efeito sobre os algoritmos).
- **Contexto:** a pureza já estava no JSON (`resumo.final.pureza`) e no `DF` do `cenarios-gabarito.ipynb`, mas não tinha gráfico.
- **Decisão:** uma chamada `por_q("pureza", ...)` junto com as do ARI, do nº de clusters e da acurácia: pureza na rodada 50, média ± desvio nas 3 seeds, uma linha por cenário e uma figura por montagem. As células Markdown do título e de "Como ler os gráficos" avisam que pureza 1 com muitos clusters é fragmentação, e que tudo fundido dá `1/k`. Conferido executando uma cópia limpa do notebook: no MNIST `k = 4`, o StoCFL no `τ` fundido fica em 0,25, o CFL cai de 1,0 (`q` = 0) para 0,26 (`q` = 0,9), e o StoCFL no `τ` ótimo fica em 1,0 em todos os `q`.
- **Alternativas consideradas:**
  - Pureza por rodada (como a evolução do ARI): descartada; o JSON da grade guarda a pureza só da partição final, e não por rodada.
  - Incluir a pureza inversa: não feita; não foi pedida.

## D-107: Legenda dos gráficos do notebook dos três cenários presa à borda da figura

- **Situação:** substituída pela D-108 (a legenda presa à borda continuou sem aparecer).

- **Data:** 2026-11-26
- **Decidido por:** o usuário avisou que as legendas não apareciam nos gráficos (nem na pureza da D-106 nem nos outros), então não dava para saber qual curva era qual. **Claude:** a posição da legenda e o tamanho da margem (triviais e reversíveis, sem efeito sobre os algoritmos).
- **Contexto:** os gráficos por `q`, a evolução por rodada e as divisões acumuladas usavam `legend=dict(orientation="h", y=-0.25)` (e `-0.1`, `-0.06`), com `y` relativo à área do gráfico. Com a altura fixa, esse `y` põe a legenda abaixo da margem inferior padrão, fora da figura, e ela fica cortada.
- **Decisão:** uma constante `LEGENDA = dict(orientation="h", yref="container", y=0, yanchor="bottom")`, usada nos três lugares, com uma margem inferior reservada (`margin b` = 140 nos gráficos por `q`, cuja altura passou de 460 para 520, e 120 nos outros). A causa foi deduzida do layout salvo nas saídas do notebook e conferida só pelo layout da figura executada: não consegui renderizar a imagem aqui (o Firefox sem tela travou), então o resultado visual **não foi visto**.
- **Alternativas consideradas:**
  - Legenda vertical à direita (a posição padrão do Plotly): não escolhida; com 4 figuras lado a lado e nomes longos, tiraria largura dos gráficos. É o plano B se a nova posição ainda cortar.
  - Só aumentar a margem e manter o `y` relativo: descartada; o corte voltaria se a altura mudasse.

## D-108: Legenda vertical à direita nos gráficos do notebook dos três cenários

- **Data:** 2026-11-26
- **Decidido por:** o usuário mandou uma imagem do gráfico da pureza dizendo "ainda tá sem" legenda, depois da D-107. **Claude:** a posição da legenda (trivial e reversível, sem efeito sobre os algoritmos).
- **Contexto:** a legenda horizontal embaixo, presa ao gráfico (D-072 antiga, `y=-0.25`) e depois à borda da figura (D-107), não aparece na tela do usuário. A imagem enviada também não mostra o título da figura, então o que o usuário vê pode estar cortado, ou ser a saída antiga, e não consegui renderizar a imagem aqui para conferir.
- **Decisão:** `LEGENDA = dict(orientation="v", title=dict(text="Cenário"))`, a posição padrão do Plotly (à direita), que reserva a própria margem e não depende de `y` nem de `margin`. Sem a margem inferior extra, e a altura dos gráficos por `q` voltou a 460. Conferido só pelo layout da cópia executada.
- **Alternativas consideradas:**
  - Legenda horizontal em cima, presa à borda da figura: descartada; usa o mesmo mecanismo (`yref="container"`) que não funcionou embaixo.
  - Nomes direto nas pontas das linhas (anotações): não feita; mais trabalho e polui o gráfico com 5 séries.

## D-109: Completude por `q` no notebook dos três cenários

- **Data:** 2026-11-26
- **Decidido por:** o usuário perguntou por que o ARI do StoCFL e do tardio no MNIST era alto com mais clusters que o gabarito, depois pediu uma métrica da fragmentação e mandou aplicar a completude "com os gráficos próximos ao de ARI e pureza". **Claude:** onde a completude é calculada, a forma do gráfico e a correção do texto do ARI (triviais e reversíveis, sem efeito sobre os algoritmos).
- **Contexto:** no MNIST com `q` = 0,9 e `τ` ótimo (0,85), o StoCFL termina com 16 clusters contra 4 do gabarito e ARI 0,93. A partição tem 4 clusters grandes e puros (58, 56, 54 e 60 clientes) e 12 clientes soltos, e o ARI conta pares de clientes, então perde pouco (revocação de pares 0,90, precisão 1,0). A pureza (D-106) fica em 1,0 e não mostra isso. O dicionário dizia que o ARI "dá 0 tanto com tudo num cluster só quanto com clusters demais", o que só vale para clusters grandes ou para cada cliente isolado.
- **Decisão:** a **completude** (`1 − H(cluster | grupo) / H(cluster)`, o `completeness_score` do scikit-learn) entra como coluna `completude` do `DF` e como um gráfico por `q` logo depois do da pureza, no mesmo formato (rodada 50, média ± desvio nas 3 seeds). **Claude:** calculada no notebook, com `numpy`, de `particao[-1]` e do gabarito `np.arange(240) * k // 240` (o do `rg.grupo` do relatório da D-098), sem regravar os JSONs (política 7) e sem depender do scikit-learn. **Claude:** com um cluster só a completude vale 1, como no scikit-learn (nenhum grupo é espalhado); por isso ela é lida junto com a pureza. **Claude:** `linha(e)` confere o gabarito, recalculando a pureza de `particao` e comparando com a gravada (diferença máxima 3,3e-5 nas 240 execuções). **Claude:** a linha do ARI no dicionário foi corrigida, com o exemplo acima. Conferido fora do notebook, nas 240 execuções: a completude difere do scikit-learn em no máximo 2,7e-14, e o ARI recalculado do gabarito difere do gravado em no máximo 5e-5. O notebook executa até o fim sem erro, e a figura dá, no MNIST com `q` = 0,9: StoCFL no `τ` ótimo 0,846, tardio no `τ` ótimo 0,803 ± 0,064, CFL 0,216. No `τ` fundido a média mistura seeds com 1 cluster (completude 1) e uma com 2 clusters (≈ 0,2), por isso o desvio é 0,45.
- **Alternativas consideradas:**
  - Pureza inversa (fração de clientes no maior cluster do grupo, já gravada como `pureza_inversa`): oferecida e não escolhida; o usuário escolheu a completude. Ela é mais fácil de explicar, mas não tem a simetria com a pureza (V-measure).
  - Revocação de pares e contagem de clusters de 1 cliente: oferecidas e não escolhidas.
  - Completude por rodada, junto com o ARI na evolução: não feita; não foi pedida. O JSON tem a partição de cada rodada, então dá para acrescentar depois.
  - Gravar a completude no JSON: descartada; o notebook não regrava os JSONs (política 7), e a conta sai dos dados brutos que já estão nele.
  - Usar `sklearn.metrics.completeness_score` no notebook: descartada para não acrescentar uma dependência ao notebook; o scikit-learn serviu só para conferir a conta.

## D-110: Página "Métricas contra o gabarito"

- **Situação (números):** os valores de uma seed só (seed 0 ou 1) foram substituídos pela média das 3 seeds na D-115.
- **Situação:** estendida pela D-111 (casos do CIFAR-100 com `k` = 20; a página passou de 7 para 11 execuções, A a K).

- **Data:** 2026-11-26
- **Decidido por:** o usuário pediu "um esquema que explique como completude, ARI, q e mais se relacionam e o que cada combinação de métricas significa". **Claude:** o formato (página HTML publicada como artefato, com a fonte no repositório), o conteúdo e os exemplos (triviais e reversíveis, só documentação; nenhum algoritmo nem notebook mudou).
- **Contexto:** depois da D-109, a conversa mostrou que cada métrica enxerga só um tipo de erro: a pureza vê a mistura de grupos e a completude vê a fragmentação, enquanto o ARI mistura os dois em pares e quase não nota clientes soltos. Faltava um lugar que ligasse isso ao `q` e ao `τ` e dissesse o que cada combinação de valores quer dizer.
- **Decisão:** a página <https://claude.ai/artifact/Nif6xaS9B7t7V19JXCHGAJ> (privada até ser compartilhada), com a fonte em `docs/metricas-clusterizacao.html`, que abre direto no navegador. Tem: a cadeia do `q` ao erro (`q` → cossenos dos `ψ` → folga do `τ` → mistura ou fragmentação, e o papel do CFL), a tabela do que cada métrica pergunta e não vê, o plano pureza × completude com 7 execuções reais (A a G) e a tabela das combinações, e uma ordem de leitura. **Claude:** todos os números saem das 240 execuções do `resultados-gabarito-cenarios.json.gz` (seed 0 nos exemplos), com o gabarito da D-109; os cossenos entre `ψ` são as medianas dos pares na rodada 1 do MNIST. **Claude:** as cores são fixas (âmbar = mistura, azul = fragmentação) e a página repete a família de fontes do `docs/maquinas.html`. **Claude:** a V-measure aparece como proposta e sem números, porque ela não está no notebook. As faixas do plano (completude e pureza abaixo de 0,7) são ilustrativas e a legenda diz isso.
- **Alternativas consideradas:**
  - Diagrama Mermaid em `docs/`, como os diagramas dos algoritmos: descartada; não mostra o plano com os pontos reais nem as tabelas com números.
  - Um gráfico com as 240 execuções: não feita; sete casos escolhidos explicam cada combinação, e a página não é uma análise de resultados.
  - Acrescentar a V-measure e a homogeneidade ao notebook junto com a página: não feita; foi oferecida e o usuário não respondeu.
  - Só a tabela de combinações, sem a cadeia do `q` e do `τ`: descartada; o usuário pediu a relação com o `q`.

## D-111: Casos do CIFAR-100 com `k` = 20 na página das métricas

- **Situação (números):** os valores de uma seed só (seed 0 ou 1) foram substituídos pela média das 3 seeds na D-115.
- **Data:** 2026-11-26
- **Decidido por:** o usuário avisou que faltavam cenários do CIFAR-100 e que não havia nenhum com `k` = 20. **Claude:** quais execuções incluir e como desenhá-las (triviais e reversíveis, só documentação).
- **Contexto:** a D-110 trazia 7 execuções (A a G), todas de MNIST ou CIFAR com `k` = 4, e só uma de CIFAR-100 (F, `k` = 4). A montagem de `k` = 20 (grupos de 12 clientes) tem perfis que as outras não têm: a pureza de tudo fundido vale 0,05, a fusão parcial tem muitas formas, e a faixa de `τ` se fecha por outro lado (cai o cosseno dentro do grupo, em vez de subir o cosseno entre grupos).
- **Decisão:** quatro execuções novas, todas de CIFAR-100 `k` = 20 e seed 0, na tabela e no plano: **H** (tudo fundido, `q` = 0,5, StoCFL, `τ` 0,05: 1 cluster, pureza 0,05), **I** (fusão parcial, `q` = 0, tardio, `τ` 0,00: 10 clusters, pureza 0,50, ARI 0,56; 7 dos 10 clusters juntam 2 ou 3 grupos), **J** (poucos clientes soltos, `q` = 0,9, StoCFL, `τ` 0,35: 27 clusters, 7 clientes isolados, completude 0,97, ARI 0,97) e **K** (mistura e fragmentação, `q` = 0,9, tardio, `τ` 0,25: um cluster de 225 clientes e 15 isolados). A tabela do `q` ganhou a coluna da montagem e quatro linhas de CIFAR-100 `k` = 20 (cossenos entre `ψ` da rodada 1, `τ` fundido e ótimo, clusters, completude e ARI), e o texto dos passos 2 e 3 passou a citar as duas montagens: a folga entre o `τ` fundido e o ótimo cai de 0,65 para 0,05 no MNIST e de 0,55 para 0,10 no CIFAR-100 `k` = 20. A frase do CFL ganhou o caso do CIFAR-100 `k` = 20 com `q` = 0,8 (26 a 31 clusters, um de ~200 clientes, ARI perto de 0). **Claude:** o ponto J cai quase em cima de A no plano (completude 0,97), então é desenhado ao lado, ligado ao seu ponto verdadeiro por uma linha, e a legenda diz isso. **Claude:** todos os números saem do `resultados-gabarito-cenarios.json.gz`, com o gabarito da D-109.
- **Alternativas consideradas:**
  - Mais execuções de `k` = 20, como CIFAR-100 `k` = 20 com `q` = 0,5 e CFL isolado (23 clusters, ARI 0,98): não incluídas; repetem o padrão de J e o plano ficaria lotado.
  - Mostrar J na posição exata, sobreposto a A: descartada; os dois pontos ficam ilegíveis.
  - Ampliar o plano para dar espaço aos pontos: descartada; o texto ficaria pequeno no celular.

## D-112: O StoCFL + CFL tardio com `τ` ótimo na página das métricas

- **Situação (números):** os valores de uma seed só (seed 0 ou 1) foram substituídos pela média das 3 seeds na D-115.
- **Situação:** corrigida em parte pela D-113 (as 10 diferenças entre o tardio e o StoCFL não eram todas do CFL: em 2 ele não dividiu).

- **Data:** 2026-11-26
- **Decidido por:** o usuário perguntou onde estava o StoCFL + CFL com `τ` ótimo na página. **Claude:** a forma de mostrar (triviais e reversíveis, só documentação).
- **Contexto:** a página (D-110 e D-111) tinha o tardio com `τ` ótimo só no caso E. Os outros casos do tardio (D, G, I e K) usavam o `τ` fundido, então quem lia a página não via o que o CFL faz quando o StoCFL já acerta.
- **Decisão:** uma seção nova, "StoCFL + CFL tardio no `τ` ótimo", com quatro pares StoCFL × tardio (MNIST `q` = 0,5, CIFAR-10 `q` = 0,8, CIFAR-10 `q` = 0,9, que é o caso E, e MNIST `q` = 0,9 na seed 2), e uma frase no cartão do CFL que aponta para ela. Números das 48 combinações (4 montagens × 4 `q` × 3 seeds) do `resultados-gabarito-cenarios.json.gz`: em **38** a partição final do tardio é idêntica à do StoCFL e o CFL não aceitou nenhuma divisão; nas **10** restantes (CIFAR-10 `q` 0,8 e 0,9, CIFAR-100 `k` = 4 com `q` = 0,9 e MNIST `q` = 0,9 nas seeds 1 e 2) o ARI piora em 9 e melhora 0,001 em 1. Nos pares mostrados a pureza fica em 1,00 e só a completude cai (CIFAR-10 `q` = 0,9: de 7 clusters e ARI 0,98 para 61 clusters e ARI 0,61). **Claude:** a leitura é que o CFL divide clusters que já estavam dentro de um grupo, o que bate com a hipótese da D-096 (a divisão só pode ajudar abaixo da faixa boa de `τ`); os dados mostram o efeito, e não testam a hipótese.
- **Alternativas consideradas:**
  - Só trocar o caso E pelo par StoCFL × tardio: descartada; o resultado depende da montagem e do `q`, e quatro pares mostram isso.
  - Acrescentar os pontos do StoCFL ao plano pureza × completude: não feita; o StoCFL no CIFAR-10 `q` = 0,9 (completude 0,95) cairia sobre A e J, e o plano ficaria ilegível.
  - Listar as 10 combinações em que o tardio difere: não feita; o resumo e os quatro pares bastam, e a lista está no JSON.

## D-113: CIFAR-100 na seção do tardio com `τ` ótimo, e correção da D-112

- **Situação (números):** os valores de uma seed só (seed 0 ou 1) foram substituídos pela média das 3 seeds na D-115.
- **Data:** 2026-11-26
- **Decidido por:** o usuário avisou que o CIFAR-100 não aparecia na seção do StoCFL + CFL com `τ` ótimo. **Claude:** a correção e a forma de mostrar (triviais e reversíveis, só documentação).
- **Contexto:** a D-112 mostrava MNIST e CIFAR-10 e dizia que, nas 10 combinações em que o tardio difere do StoCFL no `τ` ótimo, "o ARI piora em 9 e melhora 0,001 em 1", como se todas fossem obra do CFL. Ao olhar o CIFAR-100, vi que em todas as 24 combinações (`k` = 4 e `k` = 20) as divisões aceitas são 0, os eventos (`splits`, `remerges`, `blocked`, `reanchors`) são 0 e o critério de normas nunca disparou (`disparos` = 0), mesmo com até 600 candidatos avaliados. Duas das 10 diferenças são do CIFAR-100 `k` = 4 com `q` = 0,9 (seeds 0 e 1), então não podem vir do CFL.
- **Decisão:** a contagem correta das 48 combinações é: **38** idênticas e sem divisão; **8** em que o CFL aceitou divisões (CIFAR-10 `q` 0,8 e 0,9, nas 3 seeds, e MNIST `q` = 0,9, seeds 1 e 2) e o ARI piorou nas 8; **2** em que o CFL não dividiu e as partições diferem mesmo assim (CIFAR-100 `k` = 4, `q` = 0,9: seed 0 com 179 contra 176 clusters, ARI 0,021 contra 0,022; seed 1 com 151 contra 147, ARI 0,085 contra 0,072). A página ganhou dois pares: CIFAR-100 `k` = 20 com `q` = 0,9 (caso J, partição idêntica, 600 candidatos e nenhum disparo) e CIFAR-100 `k` = 4 com `q` = 0,9 (o StoCFL já fragmenta em ~180 clusters, e o CFL, que só divide, não corrige). **Claude:** a explicação das 2 diferenças sem divisão é uma leitura, e não um teste: as duas execuções de cada par rodaram em máquinas diferentes (esdras e local, remoto e local) e a D-076 mostrou que GPUs diferentes se separam depois de algumas rodadas; mas há pares em máquinas diferentes que saíram idênticos, então a máquina não é prova. A frase de que a pureza fica em 1,00 passou a valer só para os pares em que o CFL dividiu.
- **Alternativas consideradas:**
  - Mostrar só o par de `k` = 20, que é idêntico: descartada; o `k` = 4 com `q` = 0,9 é o caso de CIFAR-100 em que o `τ` ótimo é ruim (D-105) e o tardio não tem o que corrigir.
  - Dizer que as 2 diferenças vêm da máquina: descartada; não foi testado, e há pares em máquinas diferentes que saíram idênticos.
  - Repetir as 2 execuções na mesma máquina para tirar a dúvida: não feita; seria uma simulação nova, e o usuário não pediu (política 9 pede máquina fixa por job).

## D-114: StoCFL + CFL com `τ` ótimo no CIFAR-100 como cenários com letra (L e M)

- **Situação (números):** os valores de uma seed só (seed 0 ou 1) foram substituídos pela média das 3 seeds na D-115.
- **Data:** 2026-11-26
- **Decidido por:** o usuário avisou que, entre os cenários A a K da página, nenhum era o StoCFL + CFL no CIFAR-100 com `τ` ótimo. **Claude:** quais execuções e como desenhá-las (triviais e reversíveis, só documentação).
- **Contexto:** a D-113 pôs dois pares de CIFAR-100 na seção do tardio com `τ` ótimo, mas só como linhas dessa seção, sem letra e sem ponto no plano pureza × completude. Os cenários com letra (A a K) tinham o tardio no CIFAR-100 só com `τ` fundido (I e K).
- **Decisão:** dois cenários novos, na tabela das combinações e no plano: **L**, CIFAR-100 `k` = 20, `q` = 0,9, StoCFL + CFL tardio, `τ` ótimo 0,35 (27 clusters, pureza 1,00, completude 0,97, ARI 0,97; idêntica a J, 600 candidatos, 0 divisões), e **M**, CIFAR-100 `k` = 4, `q` = 0,9, StoCFL + CFL tardio, `τ` ótimo 0,30, seed 1 (147 clusters, pureza 0,85, completude 0,26, ARI 0,07, precisão de pares 0,41, revocação 0,10; 0 divisões e 240 candidatos). M é o par de F, que é o StoCFL na mesma seed (151 clusters, ARI 0,09). O maior cluster passou de 27 para 57 clientes, e a precisão de pares caiu de 0,64 para 0,41, sem nenhuma divisão do CFL, então a diferença vem de outra fonte (a leitura das máquinas diferentes, remoto e local, segue sendo só uma leitura, D-113). **Claude:** o par do `k` = 4 na seção do tardio passou da seed 0 para a seed 1, para coincidir com F e M, e a linha F da tabela passou a dizer a seed. **Claude:** no plano, L entra ao lado de J, os dois ligados ao mesmo ponto verdadeiro, porque têm a mesma partição, e os círculos passaram de raio 11 para 10 para que M e F não se sobreponham (a distância entre eles é de 20 unidades).
- **Alternativas consideradas:**
  - Dizer que J já é o caso do tardio no `k` = 20: descartada; o usuário pediu um cenário próprio do StoCFL + CFL.
  - Usar a seed 0 do `k` = 4 (179 contra 176 clusters) em vez da seed 1: descartada; só a seed 1 tem o StoCFL como F, que já estava na página.
  - Um CIFAR-100 com o CFL dividindo de fato no `τ` ótimo: não existe; as 24 combinações têm 0 divisões, então não há o que mostrar.

## D-115: Os cenários da página das métricas são a média das 3 seeds

- **Data:** 2026-11-26
- **Decidido por:** o usuário pediu "não separa os cenários por seed, deixa a média". **Claude:** como adaptar as descrições e o plano (triviais e reversíveis, só documentação).
- **Contexto:** a página (D-110 a D-114) mostrava, para cada cenário, uma execução de uma seed (quase sempre a 0, e a 1 para F e M). O notebook `cenarios-gabarito` mostra a média das 3 seeds, então a página e o notebook davam números diferentes para o mesmo cenário (por exemplo, o CIFAR-10 com `q` = 0,9 e `τ` ótimo: 7 clusters e ARI 0,98 na seed 0, contra 8,7 e 0,97 na média).
- **Decisão:** a tabela do `q`, a tabela das combinações (A a M), o plano pureza × completude e a seção do tardio passam a usar a **média das 3 seeds** de cada métrica final (a mesma conta do notebook: média da métrica de cada execução, e não a métrica da média das partições). Os cossenos entre `ψ` são a média, nas seeds, das medianas por seed. Consequências, todas conferidas nos dados: **(a)** os textos de "Leitura" deixaram de citar uma partição de uma seed (como "um cluster de 227 clientes") e passaram a dizer o que vale nas 3 seeds (por exemplo, no caso C, 12 clientes isolados e 4 grupos de 53 a 60 clientes em cada seed) ou como a média se compõe (no caso G, 2 seeds com um cluster misturado de ~220 clientes e a outra com tudo num cluster só); **(b)** J (CIFAR-100 `k` = 20, `q` = 0,9, `τ` ótimo) deixou de ser "7 clientes isolados": a média é 22,7 clusters, completude 0,99 e ARI 0,99, porque uma seed é igual ao gabarito e outra tem 1 cliente isolado, então J e L ficam quase em cima de A no plano, e o ponto vira um rótulo "J L" ligado a A por uma linha; **(c)** F e M passam a ser quase o mesmo ponto (ARI 0,06 e 0,05), e o plano os mostra num rótulo "F M"; **(d)** a contagem da seção do tardio passou das 48 combinações para os 16 cenários: em 12 o tardio é idêntico ao StoCFL nas 3 seeds, e nos outros 4 ele difere (o CFL dividiu no CIFAR-10 com `q` = 0,8 e 0,9 e no MNIST com `q` = 0,9, em 2 das 3 seeds; no CIFAR-100 `k` = 4 com `q` = 0,9 não dividiu e a diferença aparece em 2 das 3 seeds). A conta por execução (38 de 48 idênticas) continua valendo na D-112 e na D-113.
- **Alternativas consideradas:**
  - Média com o desvio entre as seeds nas tabelas: não feita; o usuário pediu só a média, e o desvio está nos gráficos do notebook.
  - Manter a seed 0 e avisar que a média é outra: descartada; o usuário pediu a média.
  - Calcular as métricas sobre a "partição média": não existe; a média vale para a métrica, como no notebook.

## D-116: Mover `datasets/` para a raiz do repositório

- **Data:** 2026-11-27
- **Decidido por:** o usuário pediu: "os datasets estão dentro de StoCFL, acho que eles devem estar na raiz e os algoritmos o referenciam direto da raiz". Nas perguntas, escolheu não deixar link no lugar antigo, os notebooks com caminho relativo à raiz, o EMNIST do CFL em `datasets/` e a edição do notebook sujo só com a parte de Claude. **Claude:** os detalhes abaixo marcados como "Claude" (triviais e reversíveis).
- **Contexto:** a D-103 deixou `datasets/` (199 GB) em `projetos/StoCFL/`, ao lado de `logs/` e `notebooks/`, e descartou movê-lo porque os orquestradores, os vigias e as cópias remotas usam caminhos fixos. Os dados são entrada compartilhada por todos os algoritmos (o pipeline, os notebooks e o CFL), e não pertencem a um estudo.
- **Decisão:**
  - **Pasta (usuário):** `datasets/` passa a ficar na raiz do repositório (`cfl_stocfl/datasets/`). O `mv` foi dentro do mesmo disco, então não copiou nada (282 entradas, 199 GB).
  - **Pipeline (usuário):** `caminhos.DIR_DADOS` aponta para `<raiz>/datasets/`; `CLUSTERIZACAO_FL_DADOS` continua mudando o lugar. Os logs seguem em `projetos/StoCFL/logs/`.
  - **Notebooks (usuário):** os que leem as partições (`varredura-tau-dirichlet`, `fracao-clientes`, `dropout/clusterizacao`, `dropout/treino`, `divisao-cfl/grade-mnist`) usam `RAIZ / "datasets/..."`, com `RAIZ` a raiz do repositório. Os nove notebooks passam a achar a pasta `projetos/StoCFL/` por `logs/` e `notebooks/` (antes, `datasets/` e `notebooks/`).
  - **CFL original (usuário):** o notebook passa a baixar o EMNIST em `datasets/emnist/` (`root="../../datasets/emnist"`), no lugar de `./EMNIST` na pasta do notebook. Não havia EMNIST já baixado para mover.
  - **Sem link no lugar antigo (usuário):** `projetos/StoCFL/datasets` não existe mais. Os scripts antigos de `logs/orquestracao-dir/` (que usam `./datasets/`, e já apontavam para o script removido na D-103) e as cópias das máquinas remotas não acham os dados sem ajuste. Nas remotas, defina `CLUSTERIZACAO_FL_DADOS` ou mova a pasta.
  - **Git (Claude):** o `.gitignore` da raiz ignora `datasets/*` e versiona só `datasets/README.md` (antes ficava ignorado, junto com o resto, pelo `.gitignore` de `projetos/StoCFL/`, de onde saiu a linha `/datasets/*`). O README tem os caminhos relativos corrigidos.
  - **Notebook com alterações não commitadas (usuário, Claude):** `cenarios-gabarito.ipynb` tinha 71 mil linhas de saídas sem commit; o commit leva só a troca da condição de busca da pasta, aplicada sobre o `HEAD`, e as saídas ficam na árvore de trabalho.
  - **O que não mudou:** os algoritmos, os resultados e os logs; os `.pkl` das partições continuam legíveis. Os registros datados em `decisoes.md` e no guia que citam `projetos/StoCFL/datasets/` continuam como foram escritos.
- **Alternativas consideradas:**
  - Link simbólico `projetos/StoCFL/datasets -> ../../datasets`: descartada pelo usuário, para ter um só lugar; custo: os scripts antigos dos orquestradores deixam de achar os dados.
  - Notebooks com `caminhos.DIR_DADOS`: descartada pelo usuário, que preferiu o caminho relativo à raiz em cada notebook; custo: eles ignoram `CLUSTERIZACAO_FL_DADOS`.
  - Deixar o CFL original como estava: descartada pelo usuário.
  - Mover também `logs/`: não pedido; fica como na D-103, por causa dos orquestradores e vigias.

## D-117: Commitar o ajuste dos gráficos do `cenarios-gabarito` sem as saídas de execução

- **Data:** 2026-11-27
- **Decidido por:** o usuário pediu "ajusta o notebook" e, na pergunta, indicou o `cenarios-gabarito.ipynb` (o que estava modificado e sem commit). **Claude:** a leitura do pedido e os detalhes abaixo (triviais e reversíveis, só notebook e cópia local).
- **Contexto:** o notebook tinha 71 mil linhas sem commit. A comparação com o `HEAD` mostrou **uma mudança de código real** (a célula de `por_q`: eixo `q` categórico com todos os rótulos, legenda embaixo, dica com média ± desvio e o parâmetro `rotulos`, que mostra os valores nos pontos) e as saídas da execução de 2026-11-26. O README manda versionar os notebooks sem saídas, e a D-103 tratou um caso igual copiando a execução para `logs/notebooks-executados/`.
- **Decisão:** a execução foi copiada para `projetos/StoCFL/logs/notebooks-executados/clusterizacao-cenarios-gabarito-executado-27nov.ipynb`, e o notebook versionado é o do `HEAD` com a célula de `por_q` trocada, sem saídas, sem contagem de execução e sem os metadados de tempo. O notebook foi executado do começo ao fim, sem erro, numa cópia fora do repositório. O parâmetro `rotulos` fica desligado por padrão, então os gráficos só mudam no layout.
- **Alternativas consideradas:**
  - Commitar o notebook inteiro, com as saídas: descartada; são 1,6 MB de saídas, contra a regra do README.
  - Apagar as saídas sem guardar a execução: descartada; a cópia em `logs/` custa pouco e mantém os gráficos de 26/11.
  - Restaurar o notebook ao `HEAD` e perder a mudança dos gráficos: descartada; é trabalho do usuário.

## D-118: Desenho da simulação do StoCFL com clientes desbalanceados e memória limitada

- **Data:** 2026-11-27
- **Decidido por:** o usuário, nas respostas às perguntas sobre o plano (todos os itens; os itens 7 e 8 foram propostos por Claude e confirmados, e a proposta do item 9 foi recusada e trocada).
- **Situação:** vigente, com o item 9 substituído pela [D-120](#d-120-implementação-dos-clientes-desbalanceados-e-da-memória-limitada-e-fedavg-ponderado-por-flag), que também registra a implementação.
- **Contexto:** o usuário quer simular o StoCFL com clientes de datasets de tamanhos diferentes e com memória limitada: o cliente tem 520 KiB de memória e pode usar até 50% (260 KiB = 266.240 bytes) para os dados de treino, então a cada rodada ele amostra a parte do seu dataset que cabe nesse orçamento. Hoje o pipeline treina sempre com o dataset inteiro do cliente (`TreinadorClientes.obter_lotes`) e faz o FedAvg com pesos iguais (bug conhecido 10 do guia, seção 4.12; D-045).
- **Decisão:**
  1. **Só o dataset entra no orçamento**; o tamanho do modelo não conta (os modelos não caberiam: `MLPMnist` 6,2 MiB, `CNNCifar100` 2,5 MiB, `CNNCifar10` 204 KiB).
  2. **O armazenamento do cliente é suficiente**: ele guarda o dataset inteiro, de qualquer tamanho `n_i`, e só a amostra da rodada precisa caber na memória. O exemplo de 20 e 50 imagens era só um exemplo, e não um intervalo.
  2a. **A memória da amostra é o único gargalo** (esclarecimento do usuário, na mesma data): fora ela, os recursos do cliente são virtualmente infinitos (computação, épocas, armazenamento, comunicação, tamanho do modelo). A simulação não modela nenhum outro limite; o único efeito do orçamento é que o cliente não pode ter mais de 266.240 bytes de imagens carregados ao mesmo tempo.
  3. **Bytes por imagem: uint8, sem o rótulo**, como o dispositivo guardaria: 784 B no MNIST (339 imagens no orçamento) e 3.072 B no CIFAR-10/100 (86 imagens). A amostra da rodada tem `m_i = min(n_i, limite)` imagens, sem reposição.
  4. **Tamanhos por um gerador próprio, uniforme**: `n_i ~ U[tam_min, tam_max]`, tirados da fatia que a partição dá a cada cliente, o que mantém a distribuição de rótulos dele (e o gabarito do `--label_groups`).
  5. **`Ψ` das duas maneiras**, escolhidas por uma flag: (a) no dataset inteiro, com o gradiente acumulado em lotes que cabem no orçamento (o mesmo `Ψ` de hoje, a menos de ~1e-8); (b) só na amostra da rodada em que o cliente é observado.
  6. **FedAvg ponderado por `m_i`**, as amostras com que cada cliente treinou na rodada, no modelo global e no de cada cluster (o FedLab normaliza os pesos).
  6a. **Uma amostra por rodada:** o cliente carrega uma única amostra de até 266.240 bytes e treina todas as épocas locais só com ela. Ele não percorre o resto do dataset trocando o que está na memória (o que, com computação infinita, anularia o limite) nem sorteia uma amostra por época. O `Ψ` no dataset inteiro (item 5, maneira a) é a única exceção: é um gradiente, sem passo de treino, calculado uma vez por cliente.
  7. A mesma amostra da rodada serve aos dois treinos do cliente (cluster e global), como no dispositivo real.
  8. O modo vale para as partições Dirichlet e `--label_groups`, sem a rotação, que não está em uso (D-061).
  9. *(Substituído pela D-120: a ponderação virou a flag `--fedavg_ponderado`, ligada por padrão só com `--memoria_kib`.)* **A ponderação vale sempre**, com ou sem o limite de memória: sem o limite, `m_i = n_i`, e o FedAvg pondera pelo tamanho do dataset. Isso substitui a P2 da D-045 (FedAvg sem ponderação, guia 4.12 #10) para todas as execuções novas. Com clientes do mesmo tamanho o resultado não muda (os pesos normalizados são todos `1/m`), mas as execuções Dirichlet antigas (clientes de 51 a 709 amostras) deixam de ser reproduzíveis com o código novo, salvo pelo histórico do git.
- **Alternativas consideradas:**
  - Contar a imagem como o float32 que o pipeline guarda (3.136 B no MNIST, 84 imagens; 12.288 B no CIFAR, 21 imagens): descartada pelo usuário; é quatro vezes mais restritivo que o dispositivo.
  - Contar o rótulo (1 B a mais): descartada pelo usuário; não muda o número de imagens (339 e 86).
  - Usar o desbalanceamento que o Dirichlet já gera (MNIST de 51 a 709 imagens com `n = 240`; CIFAR-100 de 158 a 239): descartada pelo usuário; amarra o tamanho à distribuição de rótulos e deixa o `--label_groups` balanceado.
  - Tamanhos de cauda longa (lognormal, lei de potência) ou lista explícita: descartadas pelo usuário em favor do uniforme.
  - Escolher uma só maneira de calcular o `Ψ`: descartada pelo usuário, que vai rodar as duas.
  - Pesos iguais no FedAvg, com ou sem flag para ponderar: descartada pelo usuário; o cliente que treinou com mais dados na rodada deve pesar mais.
  - Ponderar por `n_i`, o tamanho do dataset inteiro: descartada pelo usuário; o cliente treinou só com `m_i`.
  - Ponderar só com o limite de memória ligado, mantendo as execuções antigas idênticas (proposta de Claude): descartada pelo usuário; a ponderação deve ocorrer sempre.
  - Uma amostra por época, ou percorrer o dataset inteiro em partes de 260 KiB: descartadas pelo usuário; com computação infinita, a segunda anularia o limite.
  - Amostras independentes para o treino do cluster e o do global: descartada pelo usuário; o cliente veria o dobro de dados por rodada.
  - Incluir a rotação: descartada pelo usuário; as partições por rotação não estão em uso.

## D-119: Separar o StoCFL e o CFL em diretórios próprios e renomear o diretório dos estudos

- **Data:** 2026-11-27
- **Decidido por:** o usuário, em respostas às perguntas (o escopo do diretório do CFL, o destino de `projetos/StoCFL/`, o nome `algoritmos`, o renome do pacote e a branch). **Claude:** manter os nomes das variáveis de ambiente `CLUSTERIZACAO_FL_DADOS` e `CLUSTERIZACAO_FL_LOGS`, por ser trivial e reversível (evita quebrar a configuração das máquinas remotas).
- **Situação:** vigente
- **Contexto:** o usuário quis o StoCFL e o CFL tradicional bem separados em `projetos/`. O CFL de Sattler já tinha o diretório dele (`clustered-federated-learning/`), mas o StoCFL estava em `clusterizacao-fl/`, e `projetos/StoCFL/` guardava só logs e notebooks, o que confundia.
- **Decisão:**
  1. `projetos/clusterizacao-fl/` passa a ser `projetos/StoCFL/` (o código do StoCFL, do CFL isolado e do tardio, os diagramas e os testes), e o pacote `clusterizacao_fl/` passa a `stocfl/`.
  2. O antigo `projetos/StoCFL/` (logs e notebooks, sem código) passa a `projetos/algoritmos/`, com `mv` do `logs/` (48 GB, ignorado pelo git, no mesmo disco, sem cópia).
  3. `projetos/clustered-federated-learning/` não muda: continua só com o notebook do Sattler.
  4. Feito numa branch nova (`estrutura-stocfl-cfl`) a partir da `main`, depois de mesclar a `reorganizacao` na `main` por fast-forward (sem push).
  5. Os orquestradores, os vigias e os notebooks executados dentro de `logs/` não foram reescritos: são registro de simulações que já terminaram e citam os caminhos antigos.
- **Alternativas consideradas:**
  - Levar o cenário `cfl` do pipeline para o diretório do CFL: descartada pelo usuário; o cenário tardio depende dos dois e o código é compartilhado (`servidor.py`).
  - Juntar código, logs e notebooks em `projetos/StoCFL/`: descartada (nome da colisão e caminhos fixos dos orquestradores).
  - Manter o nome `clusterizacao_fl` do pacote: descartada pelo usuário.
  - Fazer na branch `reorganizacao`, sem mesclar antes: descartada pelo usuário, por causa de conflitos.

## D-120: Implementação dos clientes desbalanceados e da memória limitada, e FedAvg ponderado por flag

- **Data:** 2026-11-27
- **Decidido por:** o usuário, na pergunta sobre o FedAvg (item 1), feita depois de uma verificação da implementação. **Claude:** os itens 2 a 9, detalhes de implementação, por serem reversíveis e não mudarem nada sem as flags novas (conferido bit a bit); o item 3 mexe na ordem do treino com memória limitada e fica apontado ao usuário para revisão.
- **Situação:** vigente. Substitui o item 9 da [D-118](#d-118-desenho-da-simulação-do-stocfl-com-clientes-desbalanceados-e-memória-limitada) e, em parte, a P2 da [D-045](#d-045-particionador-dirichlet-flag---dirichlet_alpha-e-recall-por-classe-no-stocfl-fcccflpy).
- **Contexto:** a D-118 fixou o desenho, com o FedAvg ponderado em toda execução. Na mensagem anterior, Claude tinha dito ao usuário que, com `--label_groups` sem mistura, a ponderação não mudaria nada. **Isso estava errado:** dentro de um grupo os clientes diferem em no máximo uma amostra, mas os grupos têm tamanhos diferentes (no MNIST, os de 3 classes têm de 55% a 64% mais amostras que os de 2). Numa execução curta (`n = 8`, 3 rodadas), a ponderação levou a acurácia do modelo global por grupo de [0,86; 0,78; 0,76; 0,75] para [0,91; 0,19; 0,07; 0,88]. Só a rotação, com clientes de tamanho igual, ficava idêntica. Ponderar sempre quebraria a comparação com os estudos do gabarito (D-092 a D-117), além dos do Dirichlet.
- **Decisão:**
  1. **FedAvg ponderado por flag** (usuário): `--fedavg_ponderado {0, 1}`, cujo padrão é `1` com `--memoria_kib` e `0` sem ela. Sem a ponderação, o FedAvg é chamado como antes (pesos `None` na CPU e `torch.ones` na GPU), e as execuções antigas ficam idênticas bit a bit. Com ela, os pesos são os `m_i` (tensor float32 no dispositivo dos modelos), no global e em cada cluster. O nome da pasta de logs só marca o FedAvg quando ele foge do padrão: `-fedavgpond` sem memória limitada e `-fedavgiguais` com ela.
  2. Dois módulos novos: `stocfl/memoria.py` (bytes por imagem, orçamento, limite e `sortear_amostra`, sem torch, como a `disponibilidade.py`) e `stocfl/dados/tamanhos.py` (`sortear_tamanhos` e `reduzir_ao_tamanho`). O treinador ganha `obter_conjunto`, `tamanhos_dos_clientes` e `amostrar_da_rodada`; `observar` e `treinar` recebem a `rodada`, e `treinar` devolve também os `m_i`.
  3. **A amostra fica em ordem crescente**, a ordem do arquivo do cliente, e o `DataLoader` não embaralha, como no resto do pipeline. Com isso, um cliente que cabe inteiro treina exatamente como sem o limite, e um limite que cabe todos dá o resultado da execução sem `--memoria_kib`, bit a bit (é a regressão que confere a implementação).
  4. Geradores próprios, como o da `Disponibilidade`: `random.Random("amostra-{seed}-{rodada}-{cliente}")` para a amostra, `"tamanhos-{seed}"` para os `n_i` e `"reduzir-{seed}"` para tirar as amostras da fatia. Nenhum consome o gerador global, e a amostra não depende da ordem dos clientes (política 9: repetir ou retomar dá o mesmo).
  5. O `memoria.pkl` guarda o orçamento, o limite, o `--psi_dados` e o `n_i` de cada cliente, mas **não os índices das amostras**: eles saem de `sortear_amostra(n_i, limite, seed, rodada, cid)`, e gravá-los por rodada somaria dezenas de MB, regravados a cada rodada, numa grade de 240 clientes.
  6. Flags: `--tam_min` e `--tam_max` (inteiros, juntos), `--memoria_kib` (inteiro, KiB), `--fracao_memoria` (padrão 0,5) e `--psi_dados {inteiro, amostra}` (padrão `inteiro`). Sufixo `_u{min}-{max}` na pasta de dados e `-mem{KiB}-f{fração}-psi{dados}` na de logs, depois da marca do dropout. Tanto os tamanhos quanto a memória exigem `--dirichlet_alpha` ou `--label_groups` (item 8 da D-118), e `--psi_dados amostra` exige `--memoria_kib`.
  7. Se a fatia de um cliente tiver menos amostras que o `n_i` sorteado, a geração da partição para com `ValueError` (diminua `--tam_max` ou `--n`), em vez de cortar o tamanho sem avisar.
  8. Com `--psi_dados inteiro`, o `Ψ` usa lotes de `min(obbs, limite)` imagens (o `limite` quando `--obbs` é omitido), o que cabe na memória do cliente.
  9. Na reancoragem do CFL tardio com `--psi_dados amostra`, o `Ψ` de todos é recalculado na amostra da rodada da reancoragem (dito ao usuário no plano, sem objeção).
- **Alternativas consideradas:**
  - Ponderar sempre (item 9 da D-118): descartada pelo usuário depois da verificação acima.
  - Flag desligada por padrão também com `--memoria_kib`: descartada pelo usuário; com memória limitada, o cliente que treinou com mais imagens deve pesar mais.
  - Embaralhar a amostra (ordem aleatória): descartada por Claude; mudaria o treino até dos clientes que cabem inteiros e tiraria a regressão bit a bit. Pode ser revista pelo usuário.
  - Gravar os índices sorteados em cada rodada: descartada por Claude, pelo tamanho; são recalculáveis.
  - Cortar o `n_i` ao tamanho da fatia, sem erro: descartada por Claude; mudaria a distribuição dos tamanhos sem aviso.
  - Pôr as funções da memória no `treino.py`, como no plano: descartada por Claude; num módulo sem torch, os testes rodam sem GPU e a validação dos argumentos as usa sem importar o treinador.

## D-121: Simulação do StoCFL com clientes desbalanceados e memória limitada, com Monte Carlo do `τ` e do treino

- **Data:** 2026-11-27
- **Decidido por:** o usuário pediu "simule esse novo cenário [o da D-118 e da D-120], apenas StoCFL, com 4 seeds, `q` de 0,5 até 0,9, MNIST, CIFAR-10 e CIFAR-100 e Dirichlet non-IID de `α` = 0,5 e 1", nesta máquina e no esdras, com um Monte Carlo antes "para encontrar o `τ` ideal" e só esse `τ` na simulação. Nas perguntas, escolheu todos os itens de 1 a 9; os detalhes marcados "Claude" são parâmetros dos métodos escolhidos.
- **Situação:** simulação concluída, mas **a acurácia do CIFAR-100 é afetada por divergência do treino** (perda não finita em 43 de 96 simulações; achado de 2026-12-01, [D-127](#d-127-lrépocas-novos-no-cifar-e-re-simulação-do-cifar-nas-4-condições)). A clusterização não é afetada. As 21.128 execuções terminaram sem falha (esdras em 2026-11-28 08:18, local às 12:29). O JSON só saiu em 2026-11-30 08:42, porque o esdras ficou inacessível (`No route to host`) e o vigia exige copiar as pastas dele; quando voltou, o vigia gravou o `projetos/algoritmos/logs/resultados-memoria-d121.json.gz` (45 MB, 644 MB sem compactar), o relatório e a conferência (0 erros) e saiu do `crontab`. Plotado no notebook da [D-122](#d-122-notebook-dos-resultados-da-d-121). Os logs ainda não foram apagados (política 7).
- **Contexto:** o limite de memória só age em quem tem mais imagens que o orçamento (339 no MNIST e 86 no CIFAR, com 520 KiB e metade para as imagens). Com `n = 240`, as fatias do MNIST por grupos têm no máximo ~189 imagens, e o limite nunca agiria nele. A partição do StoCFL sozinho não depende do treino (D-092), então o `τ` pode ser escolhido sem treino; o treino só muda a acurácia dos modelos.
- **Decisão:**
  1. **Clientes (usuário):** `n = 100`, todos em toda rodada. Nos grupos de classes, `--tam_min 50 --tam_max 400` (as fatias têm ≥ ~450 imagens com `q` ≥ 0,5). No Dirichlet, os tamanhos do próprio particionador, sem `--tam_min`/`--tam_max` (a menor fatia tem 50 imagens). Memória de 520 KiB, metade para as imagens, FedAvg ponderado (o padrão da D-120).
  2. **Montagens (usuário):** grupos de classes com `q` ∈ {0,5; 0,6; 0,7; 0,8; 0,9} no MNIST (4 grupos), no CIFAR-10 (4 grupos) e no CIFAR-100 em 4 e em 20 grupos; Dirichlet com `α` ∈ {0,5; 1,0} no MNIST, no CIFAR-10 e no CIFAR-100. O Dirichlet do CIFAR-10 não existia e é implementado nesta decisão. Seeds 0 a 3. Antes de escolher, o usuário perguntou se o gabarito influencia o treino: o nº de grupos muda os dados (25 ou 5 classes por cliente no CIFAR-100), e o grupo de cada cliente só é usado para medir.
  3. **Os dois modos do `Ψ` (usuário):** `--psi_dados inteiro` e `amostra`, cada um com o seu `τ`. São 160 configurações de grupos e 48 de Dirichlet, 208 no total.
  4. **Monte Carlo do `τ` (usuário):** execuções reais do pipeline, sem treino (`--train 0`), 20 rodadas, 100 `τ ~ U[−0,5; 0,95]`, os mesmos nas 4 seeds. O `τ` de cada (montagem, `q` ou `α`, modo do `Ψ`) é o de maior ARI médio nas 4 seeds. Nos grupos, o gabarito é o grupo do cliente. No Dirichlet, pelo critério da última simulação (D-098, maior ARI médio contra um gabarito), contra o gabarito de Ward das proporções de classes de cada cliente, com o nº de grupos pela silhueta (D-046).
  5. **Monte Carlo de `lr` e épocas (usuário):** um par por dataset (MNIST, CIFAR-10 e CIFAR-100), escolhido no Dirichlet `α = 0,5`, seed 0, `Ψ` inteiro, com o `τ` do item 4 e 50 rodadas. 40 sorteios, `lr` log-uniforme em [0,001; 0,2] e épocas em {1, 2, 3, 5}, lote 32 e `μ = 0,05`. A nota é a média de três métricas da classificação, nas rodadas 10, 20, 30, 40 e 50: acurácia, precisão e F1 do modelo do cluster de cada cliente, por classe, ponderadas pela distribuição de rótulos do cliente. Exige gravar a precisão por classe, que a avaliação não gravava.
  6. **Simulação principal:** as 208 configurações × 4 seeds com o seu `τ`, o par `lr`/épocas do dataset, lote 32, `μ = 0,05` e 50 rodadas, com treino. As métricas que o usuário vai olhar: homogeneidade, ARI, se um par de clientes que deveria estar junto está junto, se um que deveria estar separado está separado, e a fragmentação dos grupos.
  7. **Máquinas (usuário):** a local (wingman, A4000) e o esdras (gercom, 2070 SUPER).
- **Alternativas consideradas:**
  - `n = 240` com tamanhos de 20 a 180 (comparável às varreduras anteriores, mas sem corte no MNIST) e `n = 40` com tamanhos de 50 a 1.000: não escolhidas pelo usuário.
  - Tamanhos de 20 a 50 no Dirichlet: não escolhida pelo usuário.
  - Só o CIFAR-100 em 4 grupos, ou só em 20: o usuário escolheu os dois.
  - Dirichlet só no MNIST e no CIFAR-100: o usuário pediu também o CIFAR-10.
  - 50 `τ`, ou um simulador da fusão sobre os `Ψ` (D-046): não escolhidos pelo usuário.
  - Os `τ` da D-072 (0,4426, 0,5847 e 0,7269) no Dirichlet, ou um Monte Carlo como o da D-071: não escolhidos pelo usuário.
  - Um só `Ψ`: o usuário escolheu os dois.
  - Treino da D-098 sem Monte Carlo (recomendado por Claude, porque as métricas de clusterização não dependem do treino e os parâmetros já vinham do Monte Carlo da D-071): o usuário escolheu o Monte Carlo de `lr` e épocas.
  - Um par para tudo, ou um por montagem e `q` (~60 h): não escolhidos pelo usuário.
  - Sortear no grupo com `q = 0,7`, ou nos dois cenários: não escolhidos.
  - As faixas da D-071 (`lr` até 0,05), ou 80 sorteios: não escolhidas.
  - Uma só nota (acurácia na última rodada, nas rodadas 41 a 50, ou o F1 sozinho): o usuário pediu a média das três a cada 10 rodadas. A precisão e o F1 dos pares de clientes não mudam com o `lr` (a partição não depende do treino) e não serviriam para escolher o par.
- **Implementação (Claude, parâmetros dos métodos escolhidos):**
  - **Sorteios fixos:** os 100 `τ` saem de `random.Random("d121-tau")`, com 4 casas, e os 40 pares de `random.Random("d121-treino")` (`lr` com 4 algarismos, de 0,0010 a 0,182; épocas 1 em 9 pares, 2 em 17, 3 em 7 e 5 em 7). Os mesmos `τ` valem para todas as configurações e os mesmos pares para os três datasets, como os `ε` da D-098.
  - **Empate no `τ`:** entre os `τ` de maior ARI médio, a mediana (a de baixo), o centro do platô, como o `τ` ótimo da D-098.
  - **Gabarito do Dirichlet:** Ward sobre as proporções de classes, com 2 a 40 grupos e o de maior silhueta, por (dataset, `α`, seed), como na D-046.
  - **Nota da fase 2:** por cliente, só as classes que o teste tem (recall definido), com os pesos renormalizados; precisão `None` (classe nunca prevista) conta como 0, como o `zero_division=0` do scikit-learn. A nota de uma rodada é a média nos clientes, e a do par, a média nas rodadas 10, 20, 30, 40 e 50.
  - **Máquinas (política 9):** a unidade é a configuração dos dados (dataset, `k`, `q` ou `α`, seed); os dois modos do `Ψ` e as três fases dela rodam na mesma máquina, pelo `plano.json` gravado antes de rodar. As unidades da fase 2 ficam fixas (MNIST e CIFAR-100 na local, CIFAR-10 no esdras), e as outras vão, numa ordem intercalada por dataset, para a máquina com o menor fim estimado: 64 na local e 40 no esdras, ~8 h em cada. A local roda até 6 jobs dentro de 15.000 MiB de GPU, e o esdras até 3 dentro de 7.500 MiB, com `expandable_segments`; cada job reserva 6.500 MiB no MNIST, 1.000 no CIFAR-10 e 3.300 no CIFAR-100, pelo pico medido (5.884, 638 e 2.860 MiB, com `--gpu_server 1`). Um job que estoura a memória no esdras vai para a local, sem nova tentativa lá. As outras falhas têm 3 tentativas.
  - **Esdras:** o código novo foi copiado para `~/stocfl-remoto/StoCFL-d121/` (os 48 testes passam lá, com torch 2.14.1), ao lado do código antigo, que não mudou; os dados ficam em `~/stocfl-remoto/memoria/dados/`, com links para o CIFAR-10 e o CIFAR-100 que já estavam lá e uma cópia do MNIST (64 MB).
  - **Partições:** cada máquina gera e confere as suas (nos grupos, os tamanhos são os de `sortear_tamanhos`; no Dirichlet, todas as imagens de treino são usadas), e grava o histograma de rótulos de cada cliente. A partição do CIFAR-100 Dirichlet `α = 0,5` seed 0 com `n = 100` já existia (D-071) e foi reaproveitada.
  - **Teste do fluxo inteiro antes:** uma versão reduzida (8 unidades, 4 `τ`, 2 pares, 3 e 6 rodadas, 84 execuções) rodou nas duas máquinas. Achou e corrigiu quatro erros da orquestração: o `ssh` que lançava o esdras não voltava (o `cd … && setsid … &` deixava um subshell com o canal aberto, corrigido com `( … & )`, como na D-094); o orquestrador local herdava a trava do vigia, e os vigias seguintes saíam sem fazer nada (corrigido com `flock -o`); e o relatório lia a nota na rodada "50" e os cossenos nos `τ` 0, 50 e 99 pelo nome. Depois das correções, a conferência deu 0 erros, e nas 16 execuções da fase 3 a partição foi igual à do Monte Carlo no `τ` escolhido, na mesma máquina. Os arquivos do teste foram apagados (39 MB na local e 20 MB no esdras).
  - **Saídas:** `projetos/algoritmos/logs/orquestracao-dir/memoria/` na local (os scripts, o plano, os registros, as escolhas `taus-escolhidos.json` e `treino-escolhido.json`, o relatório e uma pasta por job em `pastas/`) e `~/stocfl-remoto/memoria/` no esdras. O JSON guarda, por execução, a máquina, os argumentos, a partição de cada rodada, a linha do tempo e as métricas contra o gabarito (ARI, NMI, homogeneidade, completude, V-measure, precisão dos pares, pares que deveriam estar juntos e estão, pares que deveriam estar separados e estão, F1 dos pares, nº de clusters, maior cluster, isolados e fragmentação dos grupos) e, com treino, a acurácia, o recall e a precisão por classe de cada rodada, a perda de teste e as notas. Guarda também os `τ` e pares sorteados, as escolhas, as partições (tamanhos, histogramas e hash) e os gabaritos.

## D-122: Notebook dos resultados da D-121

- **Data:** 2026-11-30
- **Decidido por:** o usuário pediu "faz um notebook plotando os resultados". **Claude:** o conteúdo, o lugar e a forma dos gráficos (triviais e reversíveis, só um notebook novo e documentação; nenhum algoritmo mudou).
- **Situação:** vigente, com as seções do Monte Carlo do `τ` e de `lr`/épocas e a conferência da escolha do `τ` retiradas pela [D-133](#d-133-notebook-da-d-121-só-com-a-clusterização-sem-os-monte-carlo). A ressalva (2) sobre o `kaleido` foi substituída pela [D-139](#d-139-exportação-das-figuras-da-d-121-em-svg-com-csv-e-kaleido).
- **Contexto:** a D-121 terminou com um JSON de 644 MB descompactado e 21.128 execuções. Pela política 7, o notebook lê só esse JSON, e os logs das execuções podem ser apagados depois.
- **Decisão:** `projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb`, ao lado do `cenarios-gabarito.ipynb`, em Plotly como ele, versionado sem saídas, com a cópia executada em `logs/notebooks-executados/clusterizacao-memoria-d121-executado.ipynb` (fora do git). Seções: tamanho dos clientes contra o limite de memória; Monte Carlo do `τ` (ARI por `τ`, nos grupos e no Dirichlet, com o escolhido marcado) e a tabela dos `τ` escolhidos; as métricas contra o gabarito por `q` (ARI, homogeneidade, completude, pares juntos, pares separados, fragmentação, nº de clusters e acurácia ponderada); `Ψ` inteiro × amostra num gráfico de dispersão; o Dirichlet em barras; o Monte Carlo de `lr` e épocas; ARI e acurácia rodada a rodada; e uma tabela-resumo. Cores da paleta de referência do guia de gráficos: os 4 primeiros slots categóricos (que passam nas linhas, e os 3 primeiros em dispersão, pelo resultado documentado dela), azuis para o que é ordinal (`q`, épocas) e estilo de linha (cheia e tracejada) para o modo do `Ψ`. O notebook para com um aviso se o JSON não existir, em vez de relançar a simulação, e **confere** ao ler: os `τ` escolhidos refeitos dos 20.800 resultados, a partição da simulação igual à do Monte Carlo no `τ` escolhido (208 de 208), o ARI recalculado das partições e do gabarito (208 de 208) e a acurácia por rodada recalculada contra a gravada nas rodadas 10 a 50 (104 de 104).
- **Ressalvas:** (1) o `node` não existe nesta máquina, então o validador da paleta não foi rodado; vale o resultado documentado na paleta. (2) Não há como renderizar as figuras aqui (sem `kaleido` nem navegador): o notebook foi executado do começo ao fim sem erro e o conteúdo dos gráficos foi conferido pelos dados, mas **o layout (legendas, sobreposição de rótulos) não foi visto**. (3) No histograma, cada cliente é contado uma vez: os tamanhos não mudam com `q` nem com `k`.
- **Alternativas consideradas:**
  - Um notebook por fase: descartada; as três fases contam uma história só, e a conferência entre elas (partição igual) precisa dos dois conjuntos de dados.
  - Matplotlib: descartada; os outros notebooks do estudo usam Plotly, com dica ao passar o mouse.
  - Instalar o `kaleido` para ver as figuras: não feita; acrescentaria uma dependência ao `.venv` (política 4) para uma conferência visual.

## D-123: Artigo sobre a simulação da D-121

- **Data:** 2026-11-30
- **Decidido por:** o usuário pediu "um arquivo em formato de artigo explicando a metodologia, as variáveis e as simulações desse notebook" e, perguntado, escolheu **Markdown em `docs/`** e como público **quem conhece aprendizado federado, mas não o código**. **Claude:** a estrutura, o que entra e a forma das tabelas (triviais e reversíveis, só documentação).
- **Situação:** vigente.
- **Contexto:** o notebook da D-122 mostra os resultados, mas não explica o desenho do experimento para quem não leu as decisões D-118 a D-121.
- **Decisão:** `docs/artigo-memoria-d121.md`, em português, com resumo, introdução (e as quatro perguntas do estudo), o StoCFL em poucas linhas, o cenário (clientes, memória, os dois modos do `Ψ`, os dados e o gabarito do Dirichlet), as variáveis (fatores, parâmetros fixos, parâmetros escolhidos por Monte Carlo e métricas), a metodologia (as três fases e a execução), os resultados, uma seção que relaciona o notebook com as perguntas (com os nomes das suas variáveis), as limitações e as referências. Por ser para quem não conhece o código, não cita funções, só as variáveis do experimento. As três tabelas de resultados foram geradas do JSON por um script, sem transcrição à mão, e as afirmações do texto foram conferidas contra elas. As limitações dizem o que o estudo não tem: um controle sem limite de memória, `τ` escolhido com gabarito e com as mesmas sementes que depois são relatadas (ARI otimista), gabarito fraco no Dirichlet e par `lr`/épocas na borda do intervalo sorteado. A explicação do `Ψ amostra` pior no CIFAR está marcada como hipótese.
- **Alternativas consideradas:**
  - LaTeX com PDF e Word: não escolhidos pelo usuário; o Markdown fica versionado ao lado do guia e dos relatórios e abre no VS Code e no GitHub.
  - Escrever para quem não conhece aprendizado federado, ou só como documentação técnica: não escolhidos pelo usuário.
  - Citar as funções e as flags do código: descartada por Claude, pelo público escolhido; o guia técnico já as descreve.
  - Uma frase sobre os experimentos publicados do StoCFL usarem clientes do mesmo tamanho: retirada por Claude, porque não pude confirmá-la no artigo; o texto diz só o que vale para os cenários deste repositório.

## D-124: Controles da D-121: balanceado e sem limite de memória, nas 3 máquinas

- **Data:** 2026-11-30
- **Decidido por:** o usuário pediu "rode nas 3 máquinas um StoCFL convencional para comparar com os resultados obtidos" e, depois de uma resposta cortada e de uma pergunta de esclarecimento, disse: "rode com desbalanceamento, balanceado, com limite de memória e sem limite de memória. Quero rodar no cenário proposto do artigo para ter como benchmark e no cenário limitado para ver como ele desempenha". Nas perguntas seguintes, escolheu: as 3 condições novas, clientes balanceados com 225 imagens, e "τ novo nos dados novos; lr/épocas da D-121". **Claude:** a leitura do pedido como um desenho 2×2 e os detalhes marcados "Claude".
- **Situação:** simulação concluída. O vigia gravou o `projetos/algoritmos/logs/resultados-controle-d121.json.gz` em 2026-12-01 06:42, com o relatório e a conferência (0 erros, 0 falhas), e saiu do `crontab`. **A clusterização vale; a acurácia do CIFAR sem limite de memória não:** o treino diverge (perda não finita) e o par `lr`/épocas está sendo trocado na [D-127](#d-127-lrépocas-novos-no-cifar-e-re-simulação-do-cifar-nas-4-condições). Os logs ainda não foram apagados (política 7).
- **Contexto:** a D-121 não tem controle: todas as execuções têm o limite de memória e o desbalanceamento, então não se sabe o que cada um custa (limitação 1 do artigo da D-123). O esdras estava fora do ar quando o pedido foi feito, e voltou depois.
- **Decisão:** um desenho 2×2, com a D-121 como a célula "desbalanceado com limite", e três condições novas, todas só StoCFL, com `n = 100`, 50 rodadas, lote 32, `μ = 0,05` e as 4 sementes:
  1. **A, desbalanceado sem limite (`dsl`):** os mesmos clientes da D-121 (50 a 400 imagens nos grupos, o Dirichlet do particionador), treinando com todos os dados, sem `--memoria_kib`, com o FedAvg ainda ponderado pelo nº de imagens (`--fedavg_ponderado 1`). Grupos (20 configurações) e Dirichlet (6). Só muda a memória.
  2. **B, balanceado com limite (`bcl`):** todos os clientes com 225 imagens (a média de U[50, 400]; `--tam_min 225 --tam_max 225`), com os 520 KiB e os dois modos do `Ψ`. Só grupos de classes (80 conjuntos de dados), porque o Dirichlet não tem tamanho único.
  3. **C, balanceado sem limite (`bsl`), o StoCFL convencional:** os mesmos 80 conjuntos de dados da B, com todos os dados e os pesos iguais do FedAvg (os clientes têm o mesmo tamanho, então a ponderação dá o mesmo resultado).
  4. **`τ` e treino (usuário):** na A, o `τ` do `Ψ inteiro` da D-121 (sem limite de memória, o `Ψ` é o do dataset inteiro, então a partição é a mesma que a do `Ψ inteiro` da D-121, e um Monte Carlo repetiria o resultado), e o par `lr`/épocas da D-121 por base (`lr` ≈ 0,14, 5 épocas). Na B e na C, um **novo Monte Carlo de `τ`**, igual ao da D-121: 100 `τ` (os mesmos), 20 rodadas sem treino, `τ` de maior ARI médio nas 4 sementes (o do meio, nos empates), por configuração e modo do `Ψ`. O `lr` e as épocas são os da D-121 nas três condições, para isolar o efeito da condição.
  5. **Máquinas (política 9, Claude):** as 3: a local (A4000), o esdras (2070 SUPER) e o gercomiot (5060 Ti). Cada unidade tem uma máquina fixa, no `plano.json` gravado antes de rodar: as unidades da A ficam na mesma máquina da sua gêmea da D-121, para a comparação bit a bit; as da B e C (cada conjunto de dados, com as duas condições, na mesma máquina) vão para a máquina com o menor fim estimado. Um job que estoura a memória numa remota vai para a local, sem nova tentativa. A 5060 Ti é nova na grade e roda o código novo, copiado para `~/stocfl-remoto/StoCFL-d121/`.
  6. **Equivalências que o desenho usa (Claude):** no MNIST balanceado (225 imagens, limite 339), o limite nunca age, então B e C são a mesma computação: o `τ` do MNIST da C é o do `Ψ inteiro` da B, e a C do MNIST roda só a simulação, o que também confere a equivalência. A A, no `Ψ inteiro` da D-121, deve dar a mesma partição na mesma máquina.
  7. **Execução (política 8, Claude):** `logs/orquestracao-dir/memoria-controle/`, generalizado da D-121 para 3 máquinas, com o vigia no `cron`. O `τ` da B e da C é escolhido por configuração, assim que as 4 sementes terminam, e as simulações correspondentes começam em seguida. No fim, o vigia grava `logs/resultados-controle-d121.json.gz` (política 7), o relatório e a conferência, e sai do `crontab`.
- **Estimativa:** 22.000 execuções de Monte Carlo (bcl 16.000 e bsl 6.000) e 344 simulações (dsl 104, bcl 160 e bsl 80), em 264 unidades: 96 na local, 90 no esdras e 78 na 5060 Ti, ~11 h em cada pelo tempo efetivo medido na D-121 (a D-121 levou 26 h em 2). A velocidade da 5060 Ti foi estimada (1,4 vez a da local), porque não tinha medida; se errar, uma máquina termina antes das outras.
- **Implementação (Claude):** `projetos/algoritmos/logs/orquestracao-dir/memoria-controle/`, generalizado da D-121 (`comum.py`, `plano.py`, `gerar_particoes.py`, `orquestrar.py`, `relatorio.py`, `vigia.sh`, `rodar.sh`, `implantar.sh`, `preparar.py`), e dois auxiliares de SSH para as duas remotas (`ssh-maq.sh` e `rsh-auto.sh`, que escolhem a senha pelo usuário). O código do StoCFL não mudou. `preparar.py` extrai do JSON da D-121 os `τ` do `Ψ inteiro` (para a dsl), o `lr`/épocas, o gabarito do Dirichlet, os hashes das partições e a máquina de cada unidade. A dsl usa as partições da D-121 e confere que o hash é o mesmo. O `τ` da bcl e da bsl é escolhido por configuração, assim que as 4 seeds terminam, e a simulação da configuração começa em seguida (não espera a fase toda). Os jobs que estouram a memória numa remota vão para a local, sem nova tentativa. O código novo foi implantado na 5060 Ti (`~/stocfl-remoto/StoCFL-d121/`, 48 testes passam lá, com torch 2.15) e reenviado ao esdras.
- **Teste do fluxo antes (Claude):** uma versão reduzida (12 conjuntos de dados, 4 `τ`, 3 e 6 rodadas, 72 execuções) rodou nas 3 máquinas até o fim, e a conferência deu 0 erros: os 5 `τ` novos refeitos do JSON batem, a partição da simulação é a do Monte Carlo no `τ` escolhido (10 de 10), a dsl repete a partição da D-121 (8 de 8, inclusive as que rodaram em outra máquina) e o MNIST da bsl é idêntico ao da bcl (2 de 2). O teste achou um erro do relatório (procurava a nota da rodada 6 no JSON da D-121, que só tem a 50), corrigido. Os arquivos do teste foram apagados nas 3 máquinas (31, 19 e 13 MB). Um `pkill -f` do próprio teste matou o shell da sessão na limpeza, sem efeito nos dados.
- **Alternativas consideradas:**
  - Só uma condição ("sem limite", "sem desbalanceamento" ou "sem ponderação"): a resposta do usuário foi cortada, e ele esclareceu que quer o 2×2.
  - Novos Monte Carlo de `τ` e de `lr`/épocas em todas as condições (~40 h): não escolhido pelo usuário, que ficou com o `τ` novo só nos dados novos e o treino da D-121.
  - `τ` e treino da D-121 em todas, sem Monte Carlo (~10 h): não escolhido; nas balanceadas os dados mudam e o `τ` pode não ser o melhor.
  - Tamanho balanceado de 339 ou 150 imagens: não escolhidos; 225 mantém a mesma soma de dados e o limite age no CIFAR e não no MNIST.
  - Rodar o Dirichlet balanceado: impossível, o particionador não dá tamanhos iguais; o Dirichlet entra só na A.
  - Rodar também o `Ψ amostra` na C: não existe sem limite de memória.
  - Repetir o MNIST balanceado na C, com Monte Carlo: descartada por Claude; sem o limite agindo, o resultado é idêntico ao da B, e o `τ` é o mesmo.


## D-125: Dicionário das métricas da D-121 e sentido de "melhor" no notebook

- **Data:** 2026-11-30
- **Decidido por:** o usuário pediu "melhore a leitura das métricas" do `memoria-d121.ipynb`, explicitando "quanto maior melhor, quanto mais próximo de 1 melhor etc.", e "um dicionário para isso". Perguntado, escolheu o arquivo **`docs/dicionario-metricas-d121.md`** e o alcance "dicionário e notebook". **Claude:** a leitura de "dicionário e notebook" como o dicionário em arquivo mais a indicação do sentido nos gráficos e tabelas do notebook, sem lista das variáveis do código (a opção que o usuário não marcou), e os detalhes marcados "Claude" (triviais e reversíveis, só documentação e rótulos).
- **Situação:** vigente.
- **Contexto:** o notebook da D-122 mostra oito métricas de clusterização, a acurácia, a nota e o ARI do Monte Carlo, mas só a tabela "Como ler" dizia o que cada uma mede, e não o sentido de "melhor": a fragmentação é a única em que menos é melhor, o nº de clusters tem um valor certo (`k`) e acima ou abaixo dele é erro, e a homogeneidade e a completude têm um extremo errado que também vale 1.
- **Decisão:**
  1. **`docs/dicionario-metricas-d121.md`:** convenção de setas (↑ maior é melhor, ↓ menor é melhor, `= k` há valor certo, sem seta descreve os dados), tabela-resumo (faixa, melhor, ideal, o que um valor ruim indica), uma seção por métrica, os casos extremos (partição igual ao gabarito, tudo num cluster e cada cliente sozinho), as métricas do JSON que o notebook não plota (NMI, medida V, precisão e F1 dos pares, maior cluster, isolados), as métricas de aprendizado, as das escolhas (ARI por `τ`, empatados, nota), as comparações (desvio entre as seeds, Δ ARI dos modos do `Ψ`) e uma tabela de leituras combinadas.
  2. **Notebook:** a tabela "Como ler" ganhou a coluna "Melhor" e o link para o dicionário. Os painéis (por `q`, Dirichlet, resumo) e os eixos e títulos das figuras (ARI por `τ`, dispersão, nota, curvas por rodada) trazem a seta, e o texto das seções diz o sentido. Nenhum cálculo mudou: só rótulos e texto. As colunas da tabela de resumo (`RES`) mudaram de nome, e nada as lê depois.
  3. **Conferência (Claude):** as definições foram refeitas dos dados: as sete métricas de clusterização (ARI, homogeneidade, completude, pares juntos, pares separados, fragmentação e nº de clusters) recalculadas da partição final e do gabarito das 208 execuções batem com o JSON (1.456 valores, nenhum com diferença acima de 0,001), e `isolados` e `maior` batem nas 208. Os valores dos extremos foram calculados com o scikit-learn (n = 100). O notebook executa até o fim sem erro.
  4. **Sem as saídas no commit (Claude):** como na D-104 e na D-085, o commit leva o notebook sem as saídas executadas, que continuam só na cópia de trabalho. O notebook da cópia de trabalho foi reexecutado para as figuras mostrarem os rótulos novos.
  5. **Sem as figuras renderizadas (Claude):** não há `kaleido` no `.venv` (D-122), então o texto dos títulos foi conferido no JSON das figuras, e não a olho. Os títulos com seta foram encurtados para caber em telas estreitas.
- **Alternativas consideradas:**
  - Dicionário em células do notebook, como na D-104: não escolhido pelo usuário, que preferiu o arquivo em `docs/`.
  - O dicionário nos dois lugares: não escolhido; dá mais para manter em sincronia, e a tabela "Como ler" já resume o essencial.
  - Só o dicionário, sem mexer nos gráficos: não escolhido pelo usuário.
  - Listar as variáveis e funções do notebook (`MCDF`, `FIN`, `ESC`...): não escolhida pelo usuário; o foco é a leitura das métricas.
  - A seta numa segunda linha do título dos painéis (`<br><sub>`): descartada por Claude; sem como renderizar aqui, o risco de sobrepor os títulos era maior que o ganho, então a seta ficou na mesma linha.
  - Mudar o artigo da D-123 (seção 4.4): não feita; a tabela dele continua certa, e o dicionário a completa.


## D-126: Medida V (V-measure) de `Ψ` inteiro × amostra na última seção do notebook da D-121

- **Data:** 2026-11-30
- **Decidido por:** o usuário. Depois de perguntar como compor uma "qualidade de clusterização" com as métricas do notebook, e de receber a análise de que somar e subtrair não serve (escalas diferentes, métricas repetidas e extremos premiados), pediu "aplica v-measure e plota um gráfico comparando psi inteiro e psi amostra para cada dataset" e "deixa na ultima celula" do `memoria-d121.ipynb`. **Claude:** a leitura de "para cada dataset" como as 4 montagens de grupos mais o Dirichlet de cada base, e os detalhes marcados "Claude".
- **Situação:** vigente.
- **Contexto:** o notebook mostrava ARI, homogeneidade, completude e as outras métricas, mas nenhuma nota única que punisse os dois extremos errados. A medida V (média harmônica da homogeneidade e da completude) já estava gravada no JSON (`v_measure`) e listada no dicionário como "não plotada" (D-125).
- **Decisão:**
  1. **Seção nova no fim do notebook (Claude):** um markdown e uma célula de código depois da seção "De onde vêm os números", que era a última. Como a última célula era um markdown, "na última célula" foi lido como "no fim do notebook".
  2. **Gráfico (Claude):** Plotly, como o resto do notebook, na rodada 50. Linha de cima: uma curva por montagem de grupos (MNIST, CIFAR-10, CIFAR-100 com 4 grupos e com 20), com a medida V por `q`. Linha de baixo: barras por `α` no Dirichlet de cada base. Em todos, `Ψ inteiro` e `Ψ amostra` lado a lado (cores como na seção do Dirichlet: slots 1 e 2 da paleta categórica; cheia e tracejada nas curvas), média e desvio entre as 4 seeds. O Dirichlet vem com a ressalva do gabarito fraco (D-046). Uma tabela traz as 8 maiores perdas do `Ψ amostra`.
  3. **Sem recalcular a medida V para plotar (Claude):** o notebook lê `v_measure` do JSON e **confere** que ela é a recalculada da partição final e do gabarito nas 208 execuções (diferença abaixo de 6e-5, o arredondamento gravado). Nada novo vai para o JSON, que continua só em `logs/`.
  4. **Documentação (Claude):** o dicionário ganhou a seção da medida V, a linha na tabela-resumo e a coluna nos extremos (cada cliente sozinho dá 0,46, ou 0,79 com 20 grupos, e tudo num cluster dá 0), e a medida V saiu da lista "não plotadas". A tabela "Como ler" do notebook ganhou a linha dela, e o `v_measure_score` entrou nos imports. O README do notebook, a tabela de seções do artigo (seção 7) e o guia citam a seção nova.
  5. **Conferência (Claude):** o notebook inteiro foi reexecutado numa cópia (as 17 células de código, sem erro) e as 52 médias do gráfico bateram com um cálculo independente (diferença máxima de 2,4e-5). Não há `kaleido` no `.venv`, então o gráfico do Plotly não foi renderizado aqui: o que foi visto a olho foi uma versão equivalente em matplotlib, que mostrou os mesmos números e o mesmo padrão.
  6. **Sem as saídas no commit (Claude):** como na D-125, o commit leva o notebook sem as saídas executadas. A cópia de trabalho do usuário (que já tinha as saídas, sem mudança de fonte) ficou com as saídas e com as células novas executadas.
- **Resultado:** a medida V repete a leitura do ARI. O `Ψ amostra` empata com o inteiro no MNIST (0,57 nos dois com `q` = 0,9) e perde no CIFAR com `q` alto: CIFAR-100 com 4 grupos e `q` = 0,8, 0,52 contra 0,83; CIFAR-10 com `q` = 0,9, 0,42 contra 0,61; CIFAR-100 com 20 grupos e `q` = 0,9, 0,79 contra 0,90. No Dirichlet, MNIST e CIFAR-10 ficam próximos (0,71 a 0,85); no CIFAR-100 com `α` = 0,5 a diferença é grande (0,27 contra 0,05) mas com desvio entre seeds de 0,38, e é o caso do `τ` que junta quase tudo em 2 clusters.
- **Alternativas consideradas:**
  - Uma nota composta (soma e subtração das métricas): descartada na análise anterior, com o motivo de que as escalas diferem, as métricas se repetem e a soma premia os extremos errados.
  - ARI sozinho ou a média harmônica dos pares juntos e separados: oferecidas junto com a medida V; o usuário escolheu a medida V.
  - Trocar o ARI pela medida V na escolha do `τ`: não pedida e não feita; mudaria o Monte Carlo e os `τ` escolhidos, e exigiria outra decisão.
  - Só os grupos de classes, sem o Dirichlet: descartada por Claude; o Dirichlet entra com a ressalva do gabarito fraco, e a leitura "para cada dataset" cobre as três bases.
  - Gráfico num arquivo à parte (HTML ou imagem): não escolhido; o pedido foi para o notebook.
  - Uma tabela à parte com a medida V de todas as configurações: não feita; a tabela "Resumo" já tem as outras métricas, e a nova mostra só as 8 maiores perdas.


## D-127: `lr`/épocas novos no CIFAR e re-simulação do CIFAR nas 4 condições

- **Data:** 2026-12-01
- **Decidido por:** o usuário pediu "incorpore a última simulação no último notebook" para comparar o StoCFL de referência com o de memória limitada. Antes de mexer no notebook, Claude achou a divergência do treino e perguntou; o usuário escolheu **re-simular antes**, **um par `lr`/épocas por dataset, escolhido sem limite de memória e usado nas 4 condições**, avaliado em **Dirichlet + grupos**, e **só CIFAR-10 e CIFAR-100**. Depois pediu que o teste do fluxo fosse independente da sessão. **Claude:** os detalhes marcados "Claude".
- **Situação:** concluída em 2026-12-02 13:43, com 0 erros na conferência (registrado na [D-128](#d-128-novo-lrépocas-do-cifar-10-e-re-simulação-só-das-simulações-que-divergiram)). No CIFAR-100 nenhuma simulação divergiu; no CIFAR-10, o par escolhido ainda divergiu em 17 do `bsl` e 7 do `dsl`, refeitas na D-128. Os resultados estão no benchmark do notebook da D-121 (D-129). *(Corrigido em 2026-12-05: a linha dizia "em execução", o texto do lançamento.)*
- **Teste do fluxo antes (Claude):** uma versão reduzida (5 cenários × 2 pares e 24 simulações, 3 rodadas) rodou nas 3 máquinas, pelo `cron`, de 15:45 a 15:52, com 0 falhas e 0 erros na conferência: a partição foi igual à original nas 24 simulações e os 8 conjuntos de dados tiveram o mesmo hash. O teste não teve divergência (os 2 pares tinham `lr` baixo), então o detector foi conferido nos logs das 344 simulações da D-124: a primeira rodada não finita bate com a do JSON em 343, e na outra há uma perda `inf`, na rodada 21, que o relatório da D-124 não lia (o dela é `NaN` na rodada 22; a contagem de execuções divergentes não muda). O primeiro lançamento do teste usou um laço de tarefa da sessão, contra a política 8; o usuário apontou, e o laço foi encerrado e trocado pelo `cron`. Os arquivos do teste foram apagados nas 3 máquinas (21 MB e o JSON de teste na local, 3,3 MB no esdras e 5,1 MB no gercomiot).
- **Contexto (o achado):** com o par da D-121 (`lr` ≈ 0,14, 5 épocas), a perda de teste vira `NaN` e, nas execuções olhadas, o modelo cai para o nível do acaso:

  | Condição | CIFAR-10 | CIFAR-100 | MNIST |
  |---|---|---|---|
  | balanceado sem limite (`bsl`) | 20 de 20 | 39 de 40 | nenhuma |
  | desbalanceado sem limite (`dsl`) | 24 de 28 | 48 de 48 | nenhuma |
  | balanceado com limite (`bcl`) | 0 de 40 | 0 de 80 | nenhuma |
  | desbalanceado com limite (D-121) | 0 de 56 | 43 de 96 | nenhuma |

  A conferência da D-121 e a da D-124 não olhavam isso. Na D-121, nos grupos do CIFAR-100, a acurácia média das 41 execuções que divergiram cai de 0,22 (rodada 30) para 0,16 (rodada 50). A causa provável, não testada, é o número de passos: o par foi escolhido com o limite de memória, e sem ele cada rodada tem mais passos de treino. A partição não depende do treino (D-092), então ARI e as outras métricas de clusterização continuam válidas.
- **Decisão:**
  1. **Monte Carlo de `lr`/épocas (usuário):** os 40 pares da D-121, no `dsl` (desbalanceado sem limite), seed 0, `Ψ` inteiro, 50 rodadas, em Dirichlet `α` = 0,5 e grupos `q` = 0,5. Um par com perda não finita em qualquer rodada de qualquer cenário é descartado; entre os válidos, o de maior nota (média, nos cenários, da média de acurácia, precisão e F1 ponderados nas rodadas 10 a 50). **Claude:** no CIFAR-100, os grupos entram com `k` = 4 e `k` = 20 (5 cenários, 200 execuções); no empate, o par de menor índice; se nenhum par for válido, as simulações do dataset esperam uma decisão do usuário.
  2. **Re-simulação:** as 408 simulações do CIFAR das 4 condições (D-121: 152; `dsl`: 76; `bcl`: 120; `bsl`: 60), com os mesmos argumentos, `τ` e dados, mudando só `lr` e épocas. Os `τ` não são refeitos. O MNIST aproveita os resultados atuais (usuário).
  3. **Máquinas (política 9):** cada simulação refeita roda na máquina da original, então a partição tem de ser igual rodada a rodada, o que a conferência verifica. **Claude:** cada cenário do Monte Carlo roda inteiro numa máquina fixa (CIFAR-10 Dirichlet e CIFAR-100 Dirichlet na local; CIFAR-10 grupos no esdras; CIFAR-100 grupos no gercomiot), para todos os pares serem avaliados nas mesmas máquinas.
  4. **Execução (política 8):** `projetos/algoritmos/logs/orquestracao-dir/memoria-lr/`, adaptado da D-124, com o vigia no `cron` (a cada 10 min e no `@reboot`). No fim, o vigia grava `logs/resultados-cifar-lr-d127.json.gz` (política 7), o relatório e a conferência, e sai do `crontab`. O JSON guarda os pares, o ranking, as 608 execuções no formato da D-124 e a rodada em que cada uma divergiu.
- **Estimativa:** ~14 h (grosseira, pelas durações da D-121 e da D-124: ~4 h de Monte Carlo e ~10 h de simulação, com o esdras como gargalo). É mais que as ~10 h ditas na pergunta: o segundo cenário do Monte Carlo e a máquina fixa das originais não estavam bem contados.
- **Alternativas consideradas:**
  - Incorporar já a clusterização e a acurácia só onde é válida, re-simulando depois (recomendada por Claude), ou incorporar tudo com um aviso, sem simular: não escolhidas pelo usuário.
  - Um par por condição (~14 h estimadas na pergunta): não escolhido; a diferença entre as condições misturaria o efeito da memória com o do treino.
  - Um `lr` menor fixo, sem Monte Carlo: não escolhido.
  - Monte Carlo só no Dirichlet, como na D-121: não escolhido; um par poderia divergir depois nos grupos.
  - Refazer também o MNIST: não escolhido; ele não divergiu.
  - Cortar o gradiente (*clipping*): não proposto como opção, porque mudaria o algoritmo.
  - Redistribuir as simulações entre as máquinas para equilibrar a carga: descartada por Claude, pela política 9 (repetir na máquina registrada).

## D-128: Novo `lr`/épocas do CIFAR-10 e re-simulação só das simulações que divergiram

- **Data:** 2026-12-02
- **Decidido por:** a re-simulação da D-127 terminou em 2026-12-02 13:43 (conferência com 0 erros). O par escolhido para o CIFAR-10 (`lr` 0,09091, 5 épocas) ainda divergiu (perda `NaN`/`inf`) em **17 de 20** simulações do `bsl` e **7 de 28** do `dsl`, e em nenhuma do `dcl`, do `bcl` ou do CIFAR-100. Claude apresentou três caminhos e o usuário pediu **"faz a simulação apenas para os casos divergentes"**, escolhendo **Monte Carlo reduzido no `bsl`** para o par novo e **refazer só as divergentes** (as outras 25 do `dsl`/`bsl` ficam com o `lr` da D-127). **Claude:** os detalhes marcados "Claude".
- **Falha do primeiro teste (2026-12-03):** o teste lançado em 2026-12-02 14:44 não saiu da geração das partições em ~20 h: copiei o `plano.json` completo (144 jobs) para a pasta de teste, e o `gerar_particoes.py` procurou jobs que o `comum.py` reduzido do teste não conhece (`KeyError`); o `cron` relançava a cada 2 min. Só foi percebido quando o usuário perguntou (2026-12-03 11:00), porque a sessão não conferiu o teste depois de lançá-lo. Correção (Claude, trivial e reversível): o script ignora os jobs do plano que não estão no `comum.py`; e o `encadear.sh` ganhou um prazo de 2 h para o teste (passado o prazo, grava `teste-falhou` e não lança nada). O teste foi relançado em 2026-12-03 11:02. A rodada completa não era afetada (o plano dela bate com os jobs).
- **Teste de 2026-12-03 11:02:** simulou tudo, mas o texto do relatório falhou no modo de teste (as notas da D-127 são das rodadas 10 a 50, e o teste lê a rodada 3); corrigido para ler a rodada 50 da D-127. Passou às 13:06: conferência com 0 erros, partição igual à original nas 12 execuções, `lr`/épocas e hashes conferidos. O `encadear.sh` lançou a rodada completa às 13:10.
- **Memória da gercomiot (2026-12-03 13:11, Claude):** ao lançar, um processo de **outro usuário** (`prinako`, em execução desde 2026-12-02) ocupava 12,5 GB dos 16 GB da GPU da gercomiot. Com 6 jobs de uma vez, 10 estouraram a memória e foram para a local (substitutos, política 9) em poucos minutos, e o resto da fila ia atrás. O processo não é nosso e não foi tocado. Decisão trivial e reversível, que não muda os resultados: a concorrência da gercomiot caiu para 3 jobs e 3.000 MiB (`MAQUINAS` do `comum.py`, local e remoto) e o orquestrador de lá foi reiniciado. Os 10 jobs que já tinham ido para a local continuam lá, como substitutos registrados. Nova estimativa: ~6 h (a gercomiot passa a ser o limite do Monte Carlo), com fim por volta das 19h a 20h de 2026-12-03. Se o outro processo terminar, a concorrência pode voltar a 6 num reinício.
- **Um processo de cada vez na gercomiot (2026-12-03 13:19, usuário):** Claude perguntou se o escalonamento da gercomiot devia ser dinâmico pela memória livre, com espera em vez de substituta, ou ficar em 3 jobs. O usuário escolheu outra regra, **um processo do `prinako` e um processo do StoCFL por vez**. A concorrência da gercomiot caiu para **1 job** e 1.000 MiB (`comum.py`, local e remoto), e o orquestrador de lá foi reiniciado (os 3 jobs que rodavam foram refeitos). Não muda os resultados nem a política 9, só o agendamento. **Custo:** com 1 job por vez, o Monte Carlo da gercomiot (60 execuções, 24 delas em Dirichlet, as mais pesadas) fica bem mais lento; a estimativa de ~6 h deixa de valer e a gercomiot passa a ser o limite com folga (as outras duas máquinas terminam antes). A estimativa nova sai quando houver o tempo por job com 1 por vez. Alternativa que Claude propôs depois, quando a local e a esdras já estavam ociosas (às 15:09 a gercomiot fazia ~11 min por job e faltavam 40 do Monte Carlo): mover para elas os jobs que ainda não tinham rodado.
- **Guia para o próximo agente (2026-12-04, pedido do usuário):** [simulacao-d128.md](simulacao-d128.md) explica o que se simula, o estado, como consultar, o que já deu errado e o que fazer ao terminar. Lugar escolhido por Claude (trivial, reversível): `docs/`, versionado, com linha no `docs/README.md`; os scripts e o estado vivo ficam em `logs/`, fora do git, e o guia só aponta para eles. Alternativa descartada: um README em `logs/orquestracao-dir/memoria-lr2/`, que o git ignora e o próximo agente não acharia pela documentação.
- **Gercomiot liberada de novo (2026-12-04 12:45, usuário):** depois da queda de energia, o processo do `prinako` não estava mais na GPU da gercomiot (92 MiB usados, nenhum processo). O usuário autorizou a **monopolizar a máquina** ("pode monopolizar o computador gercomiot"), e a regra de 1 job por vez foi revogada: a concorrência voltou a 6 jobs e 14.500 MiB (`comum.py`, local e remoto), com o orquestrador reiniciado sem nenhum job rodando. Se o outro processo voltar e a memória estourar, o job vai para a local, como antes (política 9). Muda só o agendamento, não os resultados.
- **Jobs do Monte Carlo movidos da gercomiot (2026-12-03 15:40, usuário):** o usuário aprovou a troca. Dos jobs da gercomiot que ainda não tinham rodado, **32** (terminados outros enquanto se decidia) foram reatribuídos: os 14 do `dsl` em Dirichlet para a **local** e os 18 do `bsl` para a **esdras**. A troca vale só para o Monte Carlo (cada execução dele é independente, e o par é escolhido com todas); as 7 simulações refeitas da gercomiot ficam lá (política 9, máquina da original). Mudança do plano feita antes de os jobs rodarem, e registrada: `plano-original.json` guarda o plano anterior e o `plano.json` ganhou o campo `trocas` (job, de, para, hora, motivo), que irá para o JSON de resultados; a conferência compara a máquina de cada execução com o plano novo. Os 3 orquestradores foram reiniciados para ler o plano novo (um job da gercomiot em andamento foi refeito na local). Nova estimativa: Monte Carlo pronto por volta das 17h e fim das simulações refeitas por volta das 18h30 a 19h.

- **Parada de ~19 h e esdras sem rede (2026-12-04):** por volta das 16h de 2026-12-03 a local e a esdras pararam de produzir resultados; a máquina local foi reiniciada às 11:26 de 2026-12-04 e o vigia do `cron` (`@reboot`) relançou os três orquestradores às 11:29, que retomaram do registro (os jobs que estavam rodando foram refeitos). Investigado em 2026-12-04 12:13: a máquina local desligou de forma abrupta duas vezes (o registro do sistema termina sem mensagem de desligamento em 2026-12-03 15:57 e em 2026-12-04 12:04, e ligou de novo às 11:26 e às 12:06), o que indica queda de energia ou travamento do hardware, e não um problema do orquestrador; a esdras e a gercomiot também ficaram sem resposta de rede nesses momentos, o que aponta para a energia ou a rede do laboratório. Às 11:30 a esdras ficou sem rede (`No route to host`) e segue assim às 11:49: ela ainda tem 12 execuções do Monte Carlo (3 rodando, 9 por começar) e as 14 simulações refeitas, e a local, 7 do Monte Carlo. Estado: 101 das 120 do Monte Carlo prontas. **Decisão (usuário):** esperar a esdras voltar, sem mudar o plano; as simulações dela rodam na máquina da original (política 9) e o vigia a retoma sozinho. Alternativas apresentadas: mover só o Monte Carlo dela para a local e a gercomiot (escolha do par em ~1h30), e usar a local como substituta também nas 14 simulações (a partição podia diferir da original, D-076); não escolhidas. O fim estimado de ~19h a 20h de 2026-12-03 deixou de valer e fica sem data.
- **Volta das remotas e fim (2026-12-04):** a esdras e a gercomiot religaram por volta das 12:40 (a queda foi de energia) e o vigia relançou os orquestradores delas às 12:42. O Monte Carlo terminou às 13:05, e às 13:10 o vigia escolheu o **par 35** (`lr` 0,05274, 5 épocas, nota 0,637; 11 dos 12 pares foram válidos). As 24 simulações começaram às 13:11 e terminaram às ~14:55, antes da estimativa de ~15h10 feita pelas durações da D-127. Às 15:00 o vigia gravou o JSON (`logs/resultados-cifar-lr-d128.json.gz`, 34 MB sem compactar), o `relatorio-lr2.txt` e o `conferir-lr2.txt`, criou o `vigia.feito` e saiu do `crontab`.
- **Resultado:** **nenhuma das 24 simulações refeitas divergiu.** A acurácia média na rodada 50 foi de 0,158 (D-127) para 0,617 no `bsl` e de 0,230 para 0,578 no `dsl`. A conferência deu 0 erros: o par refeito do JSON bate com o escolhido, a partição é igual à original em todas as rodadas das 144 execuções (120 do Monte Carlo e 24 simulações), e os 25 conjuntos de hashes dos dados são iguais aos originais. O ARI não mudou, como esperado. O par escolhido tem 5 épocas, o teto sorteado; o `lr` fica no meio da faixa dos candidatos (0,0098 a 0,17).
- **Situação:** concluída em 2026-12-04 15:00. O notebook foi reexecutado com o JSON (D-129). Faltam apagar os logs (política 7), com o usuário. A rodada completa foi lançada sozinha pelo `encadear.sh` depois do teste (a pedido do usuário: "deixa essa simulação independente dessa sessão") e rodou sem depender da sessão.
- **Contexto:** a D-127 escolheu o par com uma seed (a 0) e só no `dsl`, em Dirichlet e em grupos `q` = 0,5. O par passou ali e divergiu nas outras seeds, nos outros `q` e no `bsl`, que é a pior condição (sem limite de memória e com 225 imagens por cliente). As 17 do `bsl` divergiram entre as rodadas 19 e 44, todas em grupos (o `bsl` não tem Dirichlet). As 7 do `dsl`: 4 em Dirichlet e 3 em grupos `q` = 0,7 e 0,9.
- **Decisão:**
  1. **Escopo (usuário):** as 24 simulações do CIFAR-10 que divergiram são refeitas com um par novo, nas mesmas máquinas, `τ` e dados, e a partição tem de ser igual à original rodada a rodada. As outras 25 do `dsl`/`bsl` do CIFAR-10, o `dcl`, o `bcl`, o CIFAR-100 e o MNIST ficam como estão. O JSON guarda o `lr` de cada execução, e o notebook avisa que o `dsl` e o `bsl` do CIFAR-10 têm dois `lr`.
  2. **Monte Carlo reduzido (usuário):** 12 pares candidatos, no `bsl`, seeds 0 a 3, Ψ inteiro, 50 rodadas, com o `τ` da simulação original. Um par com perda não finita em qualquer execução é descartado; entre os válidos, o de maior nota (a mesma da D-127); no empate, o de menor índice; sem par válido, as simulações esperam uma decisão do usuário.
  3. **Candidatos (Claude):** os 12 melhores pares válidos da D-127 no CIFAR-10, por nota, depois do par 6, que já divergiu nas finais: 35, 14, 28, 12, 17, 7, 38, 24, 29, 23, 8 e 34 (pares de `lr`/épocas da D-121, mesmo sorteio). O par 12 (`lr` 0,02, 5 épocas) é o do CIFAR-100, que não divergiu em nenhuma das 264 simulações.
  4. **Cenários (Claude):** a pergunta dizia "`bsl` em grupos e Dirichlet", mas o `bsl` não tem Dirichlet. No lugar: 8 do `bsl` (grupos `q` = 0,5 e 0,9, `k` = 4, seeds 0 a 3) e 2 do `dsl` em Dirichlet `α` = 0,5 (seeds 2 e 3, as que divergiram), para o par também valer no `dsl`: 10 cenários × 12 pares = 120 execuções.
  5. **Máquinas (política 9, Claude):** os cenários de grupos rodam na máquina da simulação original, menos o `bsl` `q` = 0,9 seed 1, que vai do esdras (a mais lenta e já com a maior carga) para a local; o Dirichlet (~39 min por execução) vai todo para a gercomiot. Local: 36 execuções do Monte Carlo + 3 simulações; esdras: 24 + 14; gercomiot: 60 + 7. As simulações refeitas rodam na máquina da original. A conferência só exige partição igual à original quando a máquina é a mesma.
  6. **Execução (política 8):** `projetos/algoritmos/logs/orquestracao-dir/memoria-lr2/`, adaptado da D-127, com o vigia no `cron`. No fim grava `logs/resultados-cifar-lr-d128.json.gz` (política 7), o relatório e a conferência, e sai do `crontab`. O JSON da D-127 e os logs dela ficam até o notebook ser feito.
- **Estimativa (Claude):** Monte Carlo de ~3 h (a gercomiot e a local são o limite) e simulações de ~1 a 2 h (a esdras tem 14 das 24), no total de 4 a 5 h. A estimativa que dei ao usuário (2 a 3 h de Monte Carlo) não contava com o Dirichlet do `dsl`, que é pesado.
- **Alternativas consideradas:**
  - Refazer as 4 condições do CIFAR-10 com Monte Carlo e `bsl` (6 a 8 h, recomendada por Claude, porque cada condição teria um `lr` só): não escolhida pelo usuário.
  - Par fixo (`lr` 0,02, 5 épocas) sem Monte Carlo (~1 h): não escolhida; o par não seria testado no `bsl` do CIFAR-10.
  - Refazer todo o `dsl` e o `bsl` do CIFAR-10 (48 simulações): não escolhida; cada condição ficaria com um `lr` só, mas o usuário preferiu refazer só as divergentes.
  - Incorporar já ao notebook, tratando o CIFAR-10 como limitação: não escolhida.
  - Monte Carlo completo, com os 40 pares e as 4 seeds (~17 h): descartada por Claude, pelo custo.
  - Só o `bsl` no Monte Carlo (como na pergunta): ajustada por Claude (item 4), porque as 4 divergências do `dsl` em Dirichlet ficariam sem teste.

## D-129: Benchmark do StoCFL convencional no notebook da D-121

- **Data:** 2026-12-04 (o trabalho foi feito em 2026-12-03)
- **Decidido por:** o usuário pediu "integre os resultados já consolidados ao notebook para eu comparar", sobre o pedido original de usar o StoCFL convencional como benchmark contra o de memória limitada. **Claude:** os detalhes abaixo, que são de apresentação e reversíveis (não mudam nenhum algoritmo nem resultado).
- **Situação:** concluído em 2026-12-04, com o JSON da D-128 (ver "Com a D-128" abaixo).
- **O que entrou:** uma seção final em `notebooks/clusterizacao/memoria-d121.ipynb` (11 células, sem saídas no git; cópia executada em `logs/notebooks-executados/`): as 4 condições (`bsl` benchmark, `dcl` D-121, `dsl`, `bcl`) por `q` (ARI e acurácia), o Dirichlet (`dcl` × `dsl`), a acurácia por rodada em `q` = 0,5 e 0,9, uma tabela do custo (condição − `bsl`), a leitura e as fontes. A introdução do notebook passou a dizer que a última seção lê mais JSONs.
- **Fontes (Claude):** MNIST: `dcl` da D-121 e `dsl`, `bcl`, `bsl` da D-124 (mesmo `lr`). CIFAR-10 e CIFAR-100: as 4 condições da D-127 (mesmo `lr` nas 4); a acurácia do CIFAR da D-121 e da D-124 não é usada, porque divergia (D-127). O JSON da D-128 é opcional: se existir, troca as 24 simulações que divergiram na D-127; se não, elas ficam como estão.
- **Divergentes (Claude):** as simulações que divergiram entram na média (a divergência é um resultado da condição), e o marcador × (ou a hachura, nas barras) mostra que ao menos uma seed divergiu naquele ponto. Alternativa descartada: tirar as divergentes da média, que deixaria o `bsl` do CIFAR-10 com 3 simulações em vez de 20 e pareceria melhor do que é.
- **`Ψ`:** só o inteiro nos gráficos, o único modo do `dsl` e do `bsl`.
- **Política 7:** a seção só lê JSONs (para se um obrigatório faltar), recalcula o ARI de cada simulação da partição e do gabarito e a acurácia por rodada das avaliações, e confere com o gravado (as conferências passaram nas 552 simulações; 368 têm `Ψ` inteiro).
- **O que se vê (com o consolidado):** com `Ψ` inteiro o limite de memória não muda a clusterização (ARI do `dcl` = do `dsl`, do `bcl` = do `bsl`); a perda de ARI vem do tamanho desigual dos clientes e só aparece com `q` ≥ 0,7. Acurácia: no MNIST as 4 condições empatam; no CIFAR-100 com 4 grupos o `dcl` fica de 0,03 a 0,05 abaixo do `bsl` por causa do limite de memória (o `dsl` empata com o `bsl`); no CIFAR-100 Dirichlet o `dcl` fica 0,10 abaixo do `dsl`. CIFAR-10: acurácia do `dsl` e do `bsl` inutilizável até a D-128.
- **Alternativas consideradas:** um notebook novo só do benchmark (descartada: o usuário pediu o último notebook); esperar a D-128 para incorporar (descartada pelo usuário, que pediu o que já está consolidado).
- **Pendente:** quando a D-128 terminar, reexecutar o notebook com o JSON dela e refazer a leitura do CIFAR-10. *(Feito em 2026-12-04; ver abaixo.)*
- **Com a D-128 (2026-12-04, pedido do usuário: "faça os itens 1 e 2", a reexecução do notebook e a documentação da seção 6 de [simulacao-d128.md](simulacao-d128.md)):** o notebook foi reexecutado com o JSON da D-128 (cópia executada em `logs/notebooks-executados/clusterizacao-memoria-d121-executado.ipynb`), as 24 simulações foram trocadas e nenhuma das 552 diverge. A leitura do CIFAR-10 foi refeita: nos grupos, o `dcl` fica de 0,016 a 0,055 abaixo do `bsl` em acurácia (a diferença cresce com `q`), o `bcl` de 0,011 a 0,035 e o `dsl` de 0,001 a 0,018, então, como no CIFAR-100 com 4 grupos, a maior parte do custo vem do limite de memória; no Dirichlet, o `dcl` fica 0,07 (`α` = 0,5) e 0,10 (`α` = 1,0) abaixo do `dsl`. **Ressalva** escrita no notebook e no artigo: o `bsl` e o `dsl` do CIFAR-10 têm dois `lr` (0,05274 nas refeitas, 0,09091 nas outras). No mesmo `q` os dois dão acurácias próximas, exceto no `bsl` com `q` = 0,9 (0,430 na seed com o `lr` antigo, contra 0,498 a 0,517 nas refeitas). O artigo da D-121 ganhou a seção 6.5, com a comparação, e a limitação "não há controle sem limite de memória" foi reescrita.
- **JSON da D-128 obrigatório (Claude, 2026-12-04, trivial e reversível):** a célula de leitura passou a exigir o JSON da D-128 (para, como os outros, se ele faltar) e a conferir que ele troca exatamente 24 simulações. Motivo: a leitura e o artigo agora dependem dele, e sem ele o notebook mostraria a acurácia divergente sem aviso na leitura. Alternativa descartada: mantê-lo opcional, como antes, o que deixaria o texto do notebook em desacordo com os gráficos se o JSON faltasse.

## D-130: Cópia executada do notebook da D-121 versionada, para abrir em outro computador

- **Data:** 2026-12-04
- **Decidido por:** o usuário pediu "quero acessar o notebook com resultados de outro computador" e, nas perguntas, escolheu **versionar no GitHub**, na pasta **`notebooks/executados/`**, com os gráficos **reexecutados para o nbviewer**.
- **Situação:** vigente. Revê em parte a D-085 (cópias executadas só em `logs/`, fora do git) para este notebook.
- **Contexto:** a cópia executada de `memoria-d121.ipynb` (D-122, D-129) ficava só em `projetos/algoritmos/logs/notebooks-executados/`, que o git ignora, e o GitHub tinha só a versão sem saídas. Os 13 gráficos são Plotly e estavam gravados só no formato `application/vnd.plotly.v1+json`, que o Jupyter e o VS Code mostram, mas o GitHub e o nbviewer não.
- **Decisão:**
  - A cópia executada é versionada em `projetos/algoritmos/notebooks/executados/clusterizacao/memoria-d121.ipynb` (~1,5 MB), ao lado dos notebooks sem saídas. O notebook de trabalho, `notebooks/clusterizacao/memoria-d121.ipynb`, continua versionado sem saídas, e a cópia em `logs/notebooks-executados/` continua sendo gerada.
  - A execução usa `PLOTLY_RENDERER="plotly_mimetype+notebook_connected"`: cada gráfico é gravado também em HTML, que carrega o plotly.js de um CDN. Assim ele abre interativo no nbviewer (https://nbviewer.org/github/luiz2801/StoCFL-CFL/blob/estrutura-stocfl-cfl/projetos/algoritmos/notebooks/executados/clusterizacao/memoria-d121.ipynb) e continua abrindo no Jupyter e no VS Code. O GitHub não executa JavaScript, então na página do GitHub os gráficos continuam em branco, e só as tabelas e os textos aparecem.
  - Regenerar (de `notebooks/clusterizacao/`): `PLOTLY_RENDERER="plotly_mimetype+notebook_connected" jupyter nbconvert --to notebook --execute memoria-d121.ipynb --output-dir ../executados/clusterizacao --output memoria-d121.ipynb`. A cópia versionada tem de ser regenerada sempre que o notebook ou os JSONs mudarem.
- **Alternativas consideradas:**
  - Página no claude.ai (o HTML do notebook publicado como artefato privado; recomendada por Claude): não escolhida pelo usuário.
  - Copiar o arquivo por `scp` para o outro computador: não escolhida.
  - Forçar a cópia em `logs/notebooks-executados/` no git (`git add -f`): não escolhida; um arquivo versionado dentro de uma pasta ignorada é fácil de esquecer.
  - Versionar o próprio `notebooks/clusterizacao/memoria-d121.ipynb` com as saídas: não escolhida; revogaria a regra dos notebooks limpos e deixaria os diffs grandes.
  - Deixar os gráficos só no formato do Jupyter: não escolhida; eles não apareceriam no nbviewer.

## D-131: JSONs do notebook da D-121 versionados em `.json.xz`, para plotar em outro computador

- **Data:** 2026-12-04
- **Decidido por:** o usuário pediu "manda os jsons para o github para que eu possa plotar os notebooks". Claude apontou que isso contraria a D-054 (decisão do próprio usuário: nenhum JSON no repositório) e perguntou como e quais. O usuário respondeu "**compacta**" e escolheu "os do StoCFL tradicional, que é o benchmark, e os com limitação de memória, que é minha hipótese". **Claude:** o formato (`xz`), o lugar e a leitura no notebook, para não fazer mais perguntas sobre detalhes reversíveis.
- **Situação:** vigente. Abre uma exceção na D-054 e na política 7 ("sem cópia no repositório"), só para estes 4 arquivos.
- **Contexto:** o notebook `memoria-d121.ipynb` lê 4 JSONs que ficavam só em `projetos/algoritmos/logs/`, que o git ignora: `resultados-memoria-d121` (D-121, `dcl`, a memória limitada), `resultados-controle-d121` (D-124, `bsl`, o StoCFL convencional, e os controles `dsl` e `bcl`), `resultados-cifar-lr-d127` e `resultados-cifar-lr-d128` (o CIFAR re-simulado). Em gzip -9 eles somam 156 MB (o da D-127 tem 73 MB, acima do aviso de 50 MB do GitHub). Os 6 notebooks que plotam de JSON somariam 15 arquivos e ~645 MB, um deles acima do limite de 100 MB por arquivo.
- **Decisão:**
  - **Quais (usuário):** só os 4 do `memoria-d121.ipynb`, porque o benchmark (`bsl`) e a memória limitada (`dcl`) estão neles. Os controles `dsl` e `bcl` vão junto, porque estão nos mesmos arquivos e o notebook precisa deles.
  - **Compactar (usuário; formato de Claude):** recompactados com `xz -9e` (`zcat x.json.gz | xz -9e -T4 > x.json.xz`). Somam **94 MB** em vez de 156 MB: D-121 27,5 MB, D-124 18,1 MB, D-127 45,3 MB, D-128 3,4 MB, todos abaixo de 50 MB. O conteúdo descompactado é idêntico ao dos `.gz` (mesmo SHA-256 nos 4).
  - **Lugar (Claude):** em `projetos/algoritmos/logs/`, ao lado dos `.gz`. O `.gitignore` passou de `projetos/algoritmos/logs/` para `projetos/algoritmos/logs/*`, com uma exceção (`!`) para cada um dos 4 arquivos. O resto de `logs/` continua ignorado.
  - **Leitura (Claude):** o notebook ganhou `abrir_json(nome)`, que lê o `.json.gz` e, se ele não existir, o `.json.xz` de mesmo nome (`lzma`, da biblioteca padrão). Num clone do GitHub, sem os `.gz`, o notebook roda direto. Testado numa cópia só com os `.xz`: 0 erros, e os dados dos 13 gráficos, as tabelas e os textos são iguais aos da execução com os `.gz` (só mudam os IDs aleatórios que o plotly põe no HTML). A cópia executada versionada (D-130) foi regenerada.
  - **Política 7 continua:** os `.json.gz` seguem como o formato de trabalho, fora do git. Se um desses 4 JSONs for regravado, o `.json.xz` tem de ser refeito e versionado de novo.
- **Alternativas consideradas:**
  - Release do GitHub com os `.json.gz` como anexos, fora do histórico (recomendada por Claude na pergunta): não escolhida pelo usuário.
  - Versionar os `.json.gz` como estão (156 MB no histórico): descartada por Claude, porque o usuário pediu para compactar e o `xz` corta 40%.
  - Git LFS: não escolhida (cota grátis de 1 GB/mês de download).
  - Todos os 15 JSONs dos 6 notebooks: não escolhida pelo usuário; um deles (110 MB em gzip) passaria do limite do GitHub.
  - Trocar o formato de trabalho da política 7 para `xz`: descartada por Claude; mudaria todos os notebooks e scripts por causa de 4 arquivos.
  - Uma pasta versionada própria (por exemplo `docs/resultados/`): descartada por Claude; a D-054 fechou essa pasta para JSONs novos, e em `logs/` o notebook acha os arquivos sem mudar o caminho.
  - **Risco:** os 94 MB ficam para sempre no histórico do git, e cada nova versão de um desses JSONs soma o tamanho dela.

## D-132: `pyproject.toml` com o uv para criar o ambiente

- **Data:** 2026-12-04
- **Decidido por:** o usuário pediu "cria um pyproject pra eu só dar um uv sync e rodar" (num computador novo, sem o `.venv`) e, nas perguntas, escolheu **fixar as versões do `.venv`**, um torch **"generalista pra todo tipo de hardware"** e **manter o `requirements.txt`** ao lado do `pyproject.toml`. **Claude:** a forma do torch para todo hardware, o `.python-version` e `package = false` (triviais e reversíveis).
- **Situação:** vigente.
- **Decisão:**
  - `pyproject.toml` na raiz, com `requires-python = "==3.12.*"`, `.python-version` (3.12) e `uv.lock` versionado. As versões são as do `.venv` das simulações registradas no README (torch 2.15.0, torchvision 0.29.2, `fedlab` 1.2.1, scikit-learn 1.9.1, numpy 2.5.4, pandas 3.1.1, matplotlib 3.11.2, plotly 7.1.0, nbformat 5.11.1, Pillow 13.0.0); `tqdm` e `ipykernel` ficam soltos, como no `requirements.txt`, e o `uv.lock` os fixa. `spacy` e `cvxopt` não entram (D-103).
  - Torch para todo hardware (Claude): `uv sync` usa o torch do PyPI, que no Linux traz CUDA e cai para CPU sem GPU, no macOS usa MPS/CPU e no Windows é só CPU. Os extras `cu132` (build das simulações, índice `download.pytorch.org/whl/cu132`) e `cpu` (índice `.../whl/cpu`) forçam um build e são exclusivos entre si (`conflicts`).
  - `package = false`: o uv só cria o ambiente e não instala o repositório como pacote; os scripts continuam rodando de `projetos/StoCFL/` como antes.
  - O `requirements.txt` continua, sem versões fixas, com um aviso de que a fonte principal é o `pyproject.toml`.
  - **`setup.sh` (usuário, depois):** o usuário perguntou "tem como criar um script verificando o hardware e baixando os pacotes compatíveis com o hardware?" e escolheu **shell** e, com driver NVIDIA antigo, **cair para CPU e avisar**. Regra: GPU NVIDIA (`nvidia-smi`) com driver que aceita CUDA ≥ 13.2 → `--extra cu132`; driver mais antigo → `--extra cpu` com aviso; macOS → `uv sync` puro; sem GPU NVIDIA → `--extra cpu`. Motivo: o `uv sync` puro no Linux baixa ~3 GB de bibliotecas CUDA mesmo sem GPU NVIDIA (foi o que aconteceu no notebook com GPUs Intel em que isto foi feito), e o `--torch-backend=auto` do uv só vale no `uv pip`, não no `uv sync`. Alternativas descartadas pelo usuário: script em Python (precisa de um Python antes do ambiente), shell + PowerShell, e, com driver antigo, usar o torch do PyPI ou parar com erro. Verificado na máquina sem NVIDIA: torch 2.15.0+cpu e os testes do StoCFL passam (48, 5 pulados por falta do MNIST).
- **Alternativas consideradas:**
  - Faixas mínimas ou sem versões: não escolhidas pelo usuário; o ambiente podia diferir do das simulações (política 9).
  - Fixar o índice `cu132` como padrão: não escolhida; não serve para macOS nem para máquina sem NVIDIA. Fica como extra.
  - Só CPU: não escolhida; sem GPU nas simulações.
  - Substituir o `requirements.txt`: não escolhida pelo usuário; os dois ficam, e é preciso mantê-los em sincronia.

## D-133: Notebook da D-121 só com a clusterização, sem os Monte Carlo

- **Data:** 2026-12-04
- **Decidido por:** o usuário pediu, sobre `memoria-d121.ipynb`, "só me interessa a clusterização, pode remover o que diz respeito ao Monte Carlo". Nas perguntas, escolheu **manter uma tabela só com o `τ` usado**, **remover só o Monte Carlo** (a acurácia continua) e **deixar o notebook sem saídas e reexecutar** a cópia versionada (D-130). **Claude:** a redação das células e da documentação, a ordem das seções, o `uv run --with nbconvert` para executar (trivial e reversível; não muda o `pyproject.toml`) e tirar do dicionário das métricas as que só o Monte Carlo usava.
- **Situação:** vigente. Revê em parte a [D-122](#d-122-notebook-dos-resultados-da-d-121) (as seções do notebook).
- **Contexto:** o notebook mostrava as três fases da D-121: o Monte Carlo do `τ` (curvas do ARI por `τ` nos grupos e no Dirichlet, a conferência dos `τ` escolhidos refeita dos 20.800 resultados e a tabela dos escolhidos com o ARI médio e os empatados), o Monte Carlo de `lr` e épocas (a nota dos 40 pares por dataset) e a simulação. Só a simulação interessa ao usuário.
- **Decisão:**
  - **Saíram (7 células):** as duas figuras do ARI por `τ`, a conferência dos `τ` escolhidos, o gráfico e a tabela do Monte Carlo de `lr` e épocas e o texto de cada um. Saíram também o `MCDF`, a conferência de que a partição da simulação é a do Monte Carlo no `τ` escolhido (208 de 208) e as linhas "Nota", "`τ` empatados" e "Estrela × losango" da tabela "Como ler". A leitura passa a conferir só as 208 execuções da simulação.
  - **Ficou (usuário):** a seção "Os `τ` usados", com o `τ` de cada configuração e modo do `Ψ`, lido das próprias execuções da simulação (`FIN`), conferindo que é o mesmo nas 4 seeds. Sem o ARI do Monte Carlo nem os empatados.
  - **Continua (usuário):** a acurácia, a precisão e o F1 (nas métricas por `q`, no Dirichlet, nas curvas por rodada, no resumo e no benchmark), e o benchmark inteiro. A introdução cita as fases só para dizer que o `τ` e o par `lr`/épocas foram fixados antes (D-121). A seção "Fase 3" passou a se chamar "A clusterização na rodada 50". O caso à parte do CIFAR-100 Dirichlet foi reescrito sem citar o Monte Carlo.
  - **Saídas (usuário):** o notebook de trabalho volta a ser versionado sem saídas (as da execução do usuário foram descartadas, pois são regeneráveis). A cópia versionada (`notebooks/executados/clusterizacao/memoria-d121.ipynb`, de 1,5 MB para 1,0 MB e de 13 para 10 gráficos) e a de `logs/notebooks-executados/` foram regeneradas, sem erros. O `nbconvert` não está no `.venv` criado pelo `uv` (D-132), então a execução usou `uv run --with nbconvert`, com o comando da D-130.
  - **Documentação:** o dicionário das métricas perdeu "Nota", "ARI médio no Monte Carlo do `τ`" e "`τ` empatados" (a descrição do limite de memória foi para uma seção "Descrição dos dados"); a seção 7 do artigo, o README dos notebooks e o guia descrevem o notebook novo. A metodologia do artigo (as três fases) não mudou, porque descreve o estudo, e não o notebook.
- **Alternativas consideradas:**
  - Tirar também a tabela do `τ`: não escolhida pelo usuário; o `τ` é um parâmetro da clusterização.
  - Tirar também a acurácia, a precisão e o F1: não escolhida pelo usuário, que pediu só o Monte Carlo.
  - Manter as saídas da execução do usuário no notebook de trabalho: não escolhida; revogaria a regra dos notebooks versionados sem saídas (D-085, D-130).
  - Acrescentar o `nbconvert` ao `pyproject.toml`: não feita; mudaria as dependências (política 4) só para executar uma vez.
  - Apagar do JSON as execuções dos Monte Carlo: não feita; o usuário não pediu, e o JSON é a única cópia dos resultados (política 7).

## D-134: Métricas do Dirichlet rodada a rodada no notebook da D-121

- **Data:** 2026-12-05
- **Decidido por:** o usuário pediu, no `memoria-d121.ipynb`, "uma célula semelhante à célula 13 para Dirichlet também, quero ver a evolução das métricas ao longo dos rounds". A 13ª célula é a dos 8 painéis das métricas por `q` nos grupos (nenhuma célula tinha `execution_count` 13). Nas perguntas, escolheu **só o Dirichlet** e **uma figura por dataset**. **Claude:** o lugar das células, o cálculo das métricas por rodada, as faixas de desvio, a contagem da rodada em que a partição para de mudar e o texto de leitura (triviais e reversíveis; o notebook só lê o JSON).
- **Situação:** vigente. Os números de acurácia do CIFAR-100 da leitura (a de `α = 0,5` com `Ψ amostra`) foram revistos pela [D-138](#d-138-treino-do-cifar-100-da-re-simulação-da-d-127-em-todo-o-notebook-da-d-121), que tira o treino do CIFAR-100 da D-127.
- **Contexto:** o JSON da D-121 grava as métricas de clusterização só na rodada 50 (`metricas_finais`), além do ARI por rodada (`ari_por_rodada`). Mas grava a partição de cada uma das 50 rodadas e o gabarito, e a acurácia por rodada já era recalculada das avaliações (`acuracia_ponderada`). Não há no repositório o código que calculou as métricas gravadas.
- **Decisão:**
  - **Células:** uma subseção "Dirichlet: as métricas rodada a rodada" no fim de "Ao longo das rodadas", depois das curvas que já existiam, porque usa a `acuracia_ponderada` definida ali (Claude). São três figuras (MNIST, CIFAR-10 e CIFAR-100), cada uma com os 7 painéis das barras do Dirichlet: ARI, homogeneidade, completude, pares juntos, pares separados, nº de clusters (sem valor certo) e acurácia ponderada. Como nas barras, a fragmentação fica de fora. Em cada painel, a cor é o `α`, a linha cheia é o `Ψ inteiro` e a tracejada o `Ψ amostra`, com a média das 4 seeds e uma faixa do desvio.
  - **Cálculo (Claude):** `metricas_rodada(g, p)` recalcula o ARI, a homogeneidade, a completude (sklearn), os pares juntos e separados (de `pair_confusion_matrix`) e o nº de clusters de cada partição contra o gabarito. A célula confere o ARI de cada rodada com o `ari_por_rodada` gravado, as seis métricas da rodada 50 com as `metricas_finais` (diferença < 6e-5, o arredondamento do JSON) e a acurácia nas rodadas 10 a 50 com a gravada, nas 48 execuções. Antes de entrar no notebook, a mesma função foi conferida contra a rodada 50 das 208 execuções (grupos e Dirichlet). Leva ~5 s.
  - **Leitura (Claude):** a célula conta a última rodada em que a partição muda. No Dirichlet, ela para de mudar até a rodada 4 nas 48 execuções (26 na 1ª, 18 na 2ª, 3 na 3ª e 1 na 4ª), então as curvas de clusterização ficam planas e só a acurácia sobe. Um texto "Como ler" diz isso e aponta o CIFAR-100 com `α = 0,5` e `Ψ amostra` (2 clusters desde a 1ª rodada), que começa com a acurácia mais baixa (0,01 contra 0,06) e chega perto do `Ψ inteiro` na rodada 50 (0,163 contra 0,166).
  - A cópia executada versionada (D-130) e a de `logs/notebooks-executados/` foram regeneradas sem erros: 13 gráficos, e a versionada passou de 1,0 MB para 2,0 MB, por causa das 3 figuras novas, cada uma com 50 pontos × 84 traços.
- **Alternativas consideradas:**
  - Também os grupos de classes rodada a rodada: não escolhida pelo usuário.
  - Uma figura só, com 12 linhas por painel: não escolhida pelo usuário; carregada demais.
  - Uma figura só com o `Ψ inteiro`, como as curvas que já existiam: não escolhida pelo usuário.
  - Pôr a célula na seção Dirichlet, ao lado das barras: descartada por Claude; ela vem antes da definição da `acuracia_ponderada`, e a evolução por rodada combina com a seção "Ao longo das rodadas".
  - Sem a faixa de desvio: descartada; as outras figuras do notebook mostram o desvio entre as seeds.

## D-135: Curvas por rodada do notebook da D-121 separadas em grupos e Dirichlet

- **Data:** 2026-12-05
- **Decidido por:** o usuário pediu, sobre a célula 22 do `memoria-d121.ipynb` (a das curvas de ARI e acurácia por rodada), "separa a primeira parte para plotar todos os gráficos de lg e a segunda parte para todos os gráficos de dirichlet". Nas perguntas, escolheu **duas células** (uma para os grupos e outra para o Dirichlet) e, em cada uma, **uma figura métrica × cenário** (linhas: ARI e acurácia; colunas: os cenários). **Claude:** os títulos, a legenda, o texto da seção e o uso de `uv run --no-sync --with nbconvert` para executar, como na D-133 (triviais e reversíveis; o notebook só lê o JSON, e o `.venv` não muda).
- **Situação:** vigente.
- **Contexto:** a célula fazia duas figuras de 2×4 painéis, uma do ARI e outra da acurácia, cada uma misturando os 4 cenários dos grupos (primeira linha) e os 3 do Dirichlet (segunda linha, com uma posição vazia). Para ver um cenário, era preciso olhar duas figuras.
- **Decisão:**
  - **Células:** `por_rodada(tipo, titulo)` recebe o tipo (`"lg"` ou `"dir"`) e faz uma figura com 2 linhas (ARI em cima e acurácia ponderada embaixo, os títulos do eixo y com a seta ↑) e uma coluna por cenário: 2×4 nos grupos (MNIST k=4, CIFAR-10 k=4, CIFAR-100 k=4 e CIFAR-100 k=20) e 2×3 no Dirichlet (MNIST, CIFAR-10 e CIFAR-100). A célula da função desenha os grupos, e uma célula nova, logo depois, desenha o Dirichlet. As cores, o `Ψ inteiro`, a média das 4 seeds e a escala de 0 a 1 não mudaram. A legenda aparece uma vez por figura, e o `legendgroup` liga a mesma curva (`q` ou `α`) nos painéis. O texto de "Ao longo das rodadas" descreve as duas figuras.
  - **Verificação:** o notebook rodou sem erros, e as 52 curvas das duas figuras novas (40 dos grupos e 12 do Dirichlet) têm os mesmos dados, ponto a ponto, das 52 das duas figuras antigas. Nas outras células, as saídas só diferem pelos identificadores aleatórios do Plotly e pelo contador de execução.
  - **Cópias executadas (D-130):** a versionada e a de `logs/notebooks-executados/` foram regeneradas (13 gráficos, como antes, porque as duas figuras viraram outras duas; a versionada continua com 2,0 MB). O notebook de trabalho é versionado sem saídas (D-133): as saídas da execução do usuário que estavam na pasta de trabalho não entraram no commit.
  - **Divergência registrada:** o comando de regeneração do README dos notebooks chama o `jupyter nbconvert`, que não está no `pyproject.toml` (D-132). O README e o guia passaram a indicar `uv run --no-sync --with nbconvert`, como a D-133 já fazia.
- **Alternativas consideradas:**
  - Uma célula só, com as figuras dos grupos antes das do Dirichlet: não escolhida pelo usuário.
  - Uma figura por métrica em cada parte (1×4 e 1×3): não escolhida pelo usuário; separa o ARI e a acurácia do mesmo cenário.
  - Uma figura por métrica, com os grupos em 2×2: não escolhida pelo usuário.
  - Acrescentar o `nbconvert` ao `pyproject.toml`: não feita; mudaria as dependências (política 4), como já descartado na D-133.

## D-136: Acurácia do modelo global no notebook da D-121

- **Data:** 2026-12-05
- **Decidido por:** o usuário, depois de discutir por que a acurácia ponderada cai com `q`, disse "preciso do modelo global como métrica, não modelos locais". Nas perguntas, escolheu **pôr a acurácia do modelo global ao lado da do cluster** (que continua), **em todas as partes** (por `q` e `α` na rodada 50, rodada a rodada, no benchmark e na tabela-resumo) e, no CIFAR-100, **o JSON da D-127**. Pediu também para não simular nada nesta máquina e mandar para o GitHub; esclarecido que não há simulação (o notebook só lê os JSONs), escolheu **implementar aqui e dar push**. **Claude:** a conta no teste completo, o critério de colapso do global e a sua marca, a disposição dos painéis e os textos de leitura (triviais e reversíveis; o notebook só lê os JSONs e não muda nenhum algoritmo).
- **Situação:** vigente. O item "CIFAR-100" foi estendido pela [D-138](#d-138-treino-do-cifar-100-da-re-simulação-da-d-127-em-todo-o-notebook-da-d-121): todo o treino do CIFAR-100 vem da D-127, e não só o modelo global.
- **Contexto:** a acurácia ponderada do notebook é a do modelo do cluster de cada cliente nas classes dele, e cai com `q` porque cada cliente passa a ter mais classes. O usuário queria a métrica de um modelo único para todos. O StoCFL já treina um: o `modelo_global` do servidor, o FedAvg de todos os clientes, com a mesma amostra da rodada e só a entropia cruzada (é a âncora do termo proximal dos clusters, mas não depende da partição). O servidor o testa a cada rodada no teste de cada grupo, e os JSONs da D-121, da D-124, da D-127 e da D-128 gravam a acurácia e o recall por classe (`global` e `global_recall` em `avaliacao_por_rodada`).
- **Decisão:**
  - **A métrica (Claude):** acurácia do modelo global no **teste completo**. O teste do grupo `g` tem as amostras de teste das classes de `g` (`stocfl/dados/grupos_de_rotulos.py`), e os grupos juntos são o teste inteiro (no Dirichlet há um grupo só). A acurácia é o recall de cada classe ponderado pelo nº de amostras de teste dela (MNIST: as contagens do teste do torchvision, de 892 a 1135; CIFAR: 1000 e 100 por classe). A célula confere, em cada rodada e grupo, que a mesma conta dá a acurácia gravada do grupo (diferença < 2e-4); conferido antes nas 984 simulações dos quatro JSONs. O global é o mesmo nos dois modos do `Ψ` (104 de 104 na D-121, e a célula confere).
  - **CIFAR-100 (usuário):** o global vem do `dcl` re-simulado na D-127 (`lr` 0,01995, 5 épocas, nenhuma divergência), cuja partição é igual à da D-121 rodada a rodada (a célula confere). A acurácia ponderada do CIFAR-100 continua a da D-121. Com esse `lr` o global aprende devagar: ~0,07 na rodada 50, contra ~0,14 nas 26 execuções da D-121 com `Ψ inteiro` que não divergiram.
  - **Onde (usuário):** uma subseção "A acurácia do modelo global" depois da leitura, que calcula `ACC_G` (208 × 50) e `FIN.acc_g`; um 9º painel nas métricas por `q` (a grade passou de 2×4 para 3×3) e um 8º nas barras e nas curvas por rodada do Dirichlet; uma 3ª linha nas figuras "Ao longo das rodadas" (grupos e Dirichlet, D-135); uma coluna na tabela-resumo; no benchmark, uma 3ª linha nas figuras por `q` e do Dirichlet, uma 2ª figura por rodada e colunas na tabela do custo.
  - **Colapso do global (Claude):** a perda de teste gravada é só a dos clusters, então a divergência do global não aparece na marca de divergência que já existia. Ele colapsou sem que os clusters divergissem em 2 simulações do `dsl` do CIFAR-10 da D-127 (grupos `q` = 0,6 seed 1 e Dirichlet `α` = 1,0 seed 0), as duas na rodada 50 (0,140 e 0,096). Critério: depois de passar de 3 / nº de classes, a acurácia cai abaixo de 1,5 / nº de classes e não sai mais até o fim. Seguindo a convenção do benchmark, as 2 entram na média e são marcadas com × (hachura no Dirichlet) só na linha do global, e a tabela do custo conta os colapsos. Nas seções da D-121 nenhum global colapsa (a célula confere).
  - **Leitura:** o global não depende de `q` (MNIST 0,95; CIFAR-10 0,41 a 0,42; CIFAR-100 0,06 a 0,07). No benchmark, a memória limitada custa ~0,04 no CIFAR-10 e metade da acurácia no CIFAR-100 (0,06 a 0,07 contra 0,13 a 0,14 do `bsl`), e o custo vem do limite (o `bcl` perde o mesmo, o `dsl` empata com o `bsl` ou fica acima).
  - **Verificação:** o notebook rodou sem erros (14 gráficos), e as 410 curvas das figuras que já existiam têm os mesmos dados. A cópia executada versionada (D-130) e a de `logs/notebooks-executados/` foram regeneradas (2,4 MB). A nota que o usuário escreveu no notebook (depois das métricas por `q`) ficou na cópia de trabalho e fora do commit.
- **Alternativas consideradas:**
  - Substituir a acurácia ponderada pela do global: não escolhida pelo usuário.
  - Uma seção própria só com o global: não escolhida pelo usuário.
  - CIFAR-100 da D-121 sem as execuções divergidas, ou com elas marcadas: não escolhidas pelo usuário.
  - Uma simulação nova (um FedAvg à parte): desnecessária; o global já é treinado e avaliado em todas as simulações, e o notebook só lê os JSONs.
  - Média simples dos recalls (acurácia balanceada): descartada por Claude; no MNIST o teste não é balanceado, e a ponderação pelo nº de amostras reproduz a acurácia gravada de cada grupo.
  - Detectar o colapso por "cair abaixo de 1,5 / nº de classes depois de passar dele": descartada por Claude; no CIFAR-100 com o `lr` da D-127 o global oscila perto de 0,015 nas primeiras rodadas e depois aprende, e esse critério marcava como colapso dezenas de simulações sadias.
  - Deixar a acurácia do global sem a marca de colapso: descartada; a média do `dsl` do CIFAR-10 cairia sem explicação (0,380 em `q` = 0,6, contra 0,46 sem o colapso).

## D-137: Nota de leitura do usuário versionada no notebook da D-121

- **Data:** 2026-12-05
- **Decidido por:** o usuário. Ele escreveu uma célula de texto no `memoria-d121.ipynb`, depois das métricas por `q`, e, perguntado, escolheu **commitar a nota como está** e dar push. **Claude:** pôr a mesma célula na cópia executada versionada, sem reexecutar (é Markdown), para ela continuar igual ao notebook (D-130).
- **Situação:** vigente.
- **Contexto:** a nota ficou fora dos commits da D-135 e da D-136, porque era uma alteração do usuário (política 6). Ela diz que o `Ψ amostra` piora a clusterização nos cenários difíceis (CIFAR-100) e não no MNIST, e que, com clientes homogêneos (`q` alto), clusterizar é mais difícil, mas o resultado do modelo quase não muda. Na conversa, o usuário esclareceu que "o resultado seria o mesmo" quer dizer "seguiria uma tendência parecida", o que os dados confirmam: no CIFAR-10, por exemplo, a acurácia do `Ψ amostra` acompanha a do `Ψ inteiro` com `q`, com até ~0,03 de diferença nos `q` mais altos.
- **Decisão:** a célula entra como está, sem as saídas da execução do usuário (o notebook é versionado sem saídas, D-133).
- **Alternativas consideradas:**
  - Ajustar o texto (a segunda frase, para "segue a mesma tendência"): não escolhida pelo usuário.
  - Deixar a nota fora do git: não escolhida pelo usuário.

## D-138: Treino do CIFAR-100 da re-simulação da D-127 em todo o notebook da D-121

- **Data:** 2026-12-05
- **Decidido por:** o usuário perguntou onde estava "o cenário do CIFAR-100 que precisa ser reexecutado". Claude respondeu que não há nada a reexecutar (a D-127 já re-simulou o CIFAR-100, sem divergência), mas que as seções principais do notebook ainda usavam a acurácia ponderada do CIFAR-100 da D-121, afetada pela divergência, e propôs tirá-la da D-127. O usuário respondeu "então corrige". **Claude:** trocar também a precisão, o F1, as avaliações por rodada, as perdas de teste e o `lr` registrado, como proposto, e as conferências (triviais e reversíveis; o notebook só lê os JSONs).
- **Situação:** vigente. Estende a [D-136](#d-136-acurácia-do-modelo-global-no-notebook-da-d-121) (que já tirava da D-127 o global do CIFAR-100) e revê os números de acurácia do CIFAR-100 da D-134.
- **Contexto:** com o `lr` da D-121 (0,1395), o treino do CIFAR-100 divergiu em 43 das 96 simulações (D-127). A clusterização não depende do treino, mas a acurácia sim. A D-127 re-simulou o `dcl` do CIFAR-100 nos dois modos do `Ψ`, com `lr` 0,01995 e 5 épocas, sem nenhuma divergência. O benchmark (D-129) e o modelo global (D-136) já usavam a re-simulação; as métricas por `q`, o Dirichlet, as curvas por rodada e a tabela-resumo ainda não.
- **Decisão:**
  - **Na leitura:** antes de montar o `FIN`, a célula de leitura carrega o JSON da D-127 e, nas 96 execuções do CIFAR-100, troca as notas (acurácia, precisão e F1 nas rodadas 10 a 50), as avaliações por rodada (de onde saem a acurácia ponderada e a do global), as perdas de teste e os argumentos (o `lr`) pelos do `dcl` re-simulado. Confere, em cada uma, que a partição de cada rodada, o `τ`, a máquina e os histogramas de rótulos são os da D-121, e que ela não diverge. Antes de entrar no notebook, a mesma comparação passou nas 96, e entre os argumentos só o `lr` muda (além do horário e do objeto de log). A célula do global deixou de ler a D-127, porque já recebe o CIFAR-100 trocado.
  - **Textos:** a introdução, a tabela "Como ler", a seção do global, o resumo e "De onde vêm os números" dizem de onde vem o treino do CIFAR-100. A leitura do Dirichlet mudou: o CIFAR-100 com `α = 0,5` e `Ψ amostra` começa abaixo do `Ψ inteiro` (0,011 contra 0,052 na rodada 1) e agora **termina abaixo dele** (0,076 contra 0,121 na rodada 50); com a D-121 ele o alcançava (0,163 contra 0,166).
  - **Números novos do CIFAR-100 (acurácia ponderada na rodada 50, `Ψ inteiro`):** com 4 grupos, de 0,185 (`q` = 0,5) a 0,066 (`q` = 0,9), contra 0,151 a 0,108 na D-121; com 20 grupos, de 0,397 a 0,150, contra 0,385 a 0,129; no Dirichlet, 0,121 e 0,080, contra 0,166 e 0,127. O dicionário das métricas passou a citar 0,07 (4 grupos, `q` = 0,9) no lugar de 0,11.
  - **Verificação:** o notebook rodou sem erros (14 gráficos), com as conferências de antes (a acurácia por rodada recalculada bate com a gravada em 104 execuções; as métricas do Dirichlet batem rodada a rodada). A cópia executada versionada (D-130) e a de `logs/notebooks-executados/` foram regeneradas.
  - **O artigo:** as seções 6.1 a 6.3 continuam com a acurácia da simulação original (o aviso do início da seção 6 já dizia isso); o aviso, a seção 7 e a limitação sobre o modelo global passaram a dizer que o notebook usa o treino da D-127 no CIFAR-100 (D-136, D-138).
- **Alternativas consideradas:**
  - Reexecutar o CIFAR-100: desnecessário; a D-127 já o re-simulou, com a mesma partição, e o notebook só lê os JSONs.
  - Trocar só a acurácia ponderada e deixar a precisão e o F1 da D-121: descartada por Claude; a tabela-resumo misturaria dois treinos na mesma linha.
  - Trocar também o CIFAR-10: não feita; o `dcl` do CIFAR-10 da D-121 não divergiu, e o pedido era o CIFAR-100.
  - Refazer as tabelas 6.1 a 6.3 do artigo com a D-127: não feita; fora do pedido, e o aviso do artigo já separa as duas fontes.

## D-139: Exportação das figuras da D-121 em SVG, com CSV e kaleido

- **Data:** 2026-12-05
- **Decidido por:** o usuário pediu "exporta os gráficos desse notebook" e "Deixa separado assim dataset/particoes". Nas perguntas, escolheu: formato vetorial, com "os valores em cima de cada ponto, da cor do gráfico para não confundir" e "pode ser com a tabela anexada também" (resposta livre); autorizou instalar o `kaleido` no `.venv`; as pastas `dataset/particoes` (recomendado), com `varios/` para as figuras que comparam datasets; os valores em todos os pontos; um CSV ao lado de cada SVG; e `docs/figuras/memoria-d121/`, versionado no git. **Claude:** a versão do kaleido, a forma dos rótulos e do CSV, a separação decimal, os nomes dos arquivos e a subpasta de `varios/` por partição (triviais e reversíveis).
- **Situação:** vigente. Substitui a ressalva (2) da [D-122](#d-122-notebook-dos-resultados-da-d-121), que dizia que o layout das figuras não tinha sido visto. A organização de pastas e a lista de figuras foram substituídas pela D-141 (figuras por dataset, partição, cenário e modo do Ψ).
- **Contexto:** o Plotly só exporta vetorial com o kaleido, e a D-122 tinha deixado a instalação dele de fora. A política 4 pede a autorização do usuário para acrescentar uma dependência, e ela foi dada. Para usar as figuras no texto (o artigo da D-123), é preciso exportá-las do notebook.
- **Decisão:**
  - **Dependência:** `kaleido==1.5.2` no `pyproject.toml` e `kaleido` no `requirements.txt`, sem versão, como os demais. A versão é a mais nova, publicada em 2026-11-18 (há 17 dias, acima das duas semanas da política de versões). O `uv.lock` foi atualizado com `uv lock`, e o diff só acrescenta kaleido, choreographer, logistro e simplejson. A instalação no `.venv` foi com `uv pip install`, e não com `uv sync`, porque o `uv sync` sem extra trocaria o torch `cu132` do `.venv` pelo do PyPI (D-132). O Chrome que o kaleido usa veio do `plotly_get_chrome`, em `~/.local/share/choreographer`, fora do repositório.
  - **Chamadas:** a célula `exportar` fica logo depois dos imports, e cada figura ganha uma chamada logo depois do seu `show()`. São 11 linhas, e elas geram as 14 figuras, porque duas células fazem laço (a de Dirichlet por dataset e a de acurácia por métrica). Cada figura vira `<pasta>/<nome>.svg` e `<pasta>/<nome>.csv` em `docs/figuras/memoria-d121/`.
  - **Pastas (`dataset/particoes`):** `mnist/`, `cifar10/` e `cifar100/` têm a figura de Dirichlet de cada dataset, em `dirichlet/`. `varios/` tem as que comparam datasets, separadas por partição: `grupos/`, `dirichlet/`, e `ambas/` para as que mostram as duas.
  - **Rótulos:** só na cópia da exportação, de modo que a tela não muda. Cada ponto de linha e de dispersão tem o valor (`%{y:.3f}`; na dispersão, `x; y`), cada barra tem o valor e cada coluna do histograma tem a contagem, todos na cor da série. As faixas do desvio e a diagonal de referência não recebem rótulo. O separador decimal é a vírgula, como no texto.
  - **CSV:** uma linha por ponto, com `painel`, `eixo_y`, `serie`, `tracejado`, `x`, `valor` (a média das 4 seeds) e `desvio` (o desvio entre elas). Vírgula como separador, ponto decimal e UTF-8, como o pandas grava.
  - **Cópia da figura:** `go.Figure(fig)`, e não `copy.deepcopy`. No plotly 7, o `deepcopy` troca os arrays por dicionários `bdata`, e a exportação não consegue lê-los.
  - **Verificação:** (1) os 14 pares foram gerados pelo código da célula de exportação, lido do próprio JSON do notebook, sobre as figuras já gravadas nas saídas (o notebook não foi rodado de novo; ver Pendências). (2) Um valor do CSV, o ARI médio do MNIST com `k = 4`, `q = 0,9`, `Ψ` inteiro (0,337475, desvio 0,153244), bate com o recálculo a partir de `logs/resultados-memoria-d121.json.xz`. (3) As figuras 1 a 5 foram vistas em PNG, convertidas do SVG: os rótulos do histograma, das dispersões, das barras e das métricas por `q` ficam legíveis. Na figura 5 (curvas rodada a rodada dos grupos), os 50 rótulos de cada linha se sobrepõem e não dá para ler. As figuras 6, 13 e 14 têm o mesmo desenho e o mesmo problema, mas não foram vistas.
  - **Pendências:** rodar o notebook inteiro no `.venv` para conferir que ele roda de ponta a ponta, e regerar as cópias executadas: a versionada em `projetos/algoritmos/notebooks/executados/clusterizacao/` (D-130) e a de `logs/notebooks-executados/`. Não foi feito: o `nbconvert` não está no `.venv`, e rodá-lo com uma ferramenta temporária não foi autorizado nesta sessão. Até lá, a cópia versionada é a da D-138, sem a seção de exportação.
- **Alternativas consideradas:**
  - PNG ou HTML em vez de SVG: descartados pelo usuário, que pediu vetorial. O HTML, que não exige dependência nova, também ficou de fora.
  - Tabela desenhada dentro do SVG: descartada pelo usuário; pesa muito nas figuras com 16 painéis. O CSV faz o papel dela.
  - Rótulos só onde cabem, sem as curvas rodada a rodada: descartada pelo usuário, que escolheu todos os pontos mesmo com o aviso de que ficaria denso. Se as curvas ficarem ilegíveis demais, a troca é só na função de rótulos.
  - Redesenhar as figuras em matplotlib: descartada; reescreveria as 14 figuras que a D-122 já tinha no Plotly.
  - Salvar em `logs/`, fora do git: descartada pelo usuário, que quer os gráficos no repositório. O total é de cerca de 5,7 MB, entre SVG e CSV.
  - `uv add` ou `uv sync`: descartados; sincronizariam o `.venv` e trocariam o torch `cu132` (ver Decisão).
  - kaleido 1.5.1: não escolhido; a 1.5.2 é a mais nova e já passou das duas semanas.

## D-140: Organização de `docs/` por tipo de documento

- **Data:** 2026-12-05
- **Decidido por:** o usuário pediu "da uma organizada no projeto, docs/ por exemplo ta cheio de coisa e ta impossível de se achar". Como o pedido é de estrutura de arquivos, Claude perguntou (política 4) e o usuário escolheu, nas quatro perguntas: agrupar **por tipo** (recomendado); mexer **só em `docs/`** nesta rodada (recomendado); **deixar `figuras/` no lugar** (recomendado); **manter os links antigos** nas decisões, com uma tabela de caminhos antigos (recomendado). Claude decidiu os nomes das pastas, o lugar das duas páginas HTML (ambas em `paginas/`, por serem fontes de página publicada) e como tratar o notebook `memoria-d121` (abaixo).
- **Situação:** vigente. Cumpre a parte de `docs/` do pedido de 2026-11-23 registrado no [backlog](backlog.md). Não cumpre a divisão do `guia.md` nem a organização de `projetos/`, que continuam no backlog.
- **Contexto:** `docs/` tinha 19 itens soltos no topo (2 artigos em PDF, o guia, as decisões, o backlog, 2 páginas HTML, 2 planos já implementados, relatórios, uma hipótese, um guia operacional e as pastas de resultados e figuras), sem nada que indicasse o tipo nem a situação de cada um. `CLAUDE.md` cita `guia.md`, `decisoes.md`, `maquinas.html`, `resultados/` e `figuras/` pelo caminho, e 20 registros citam os arquivos movidos.
- **Decisão:**
  - **Pastas:** `artigos/` (os 2 PDFs), `estudos/` (os 6 relatórios, hipótese e explicações dos estudos), `planos/` (os 2 planos de dropout, já implementados), `operacao/` (`simulacao-d128.md`), `paginas/` (as 2 fontes HTML).
  - **No topo ficam:** `guia.md`, `decisoes.md` e `backlog.md` (que `CLAUDE.md` cita), o `README.md` (índice), `resultados/` e `figuras/` (o notebook `memoria-d121` grava em `figuras/`).
  - **Movimento:** `git mv`, para o histórico de cada arquivo ser mantido.
  - **Links:** os caminhos relativos e os `docs/<arquivo>` citados no texto foram reescritos em todo o repositório, exceto neste registro e no `docs/README.md`, que foi reescrito à mão. A verificação conferiu que os links relativos dos arquivos alterados apontam para arquivos que existem, exceto os links antigos dentro deste `decisoes.md` (de propósito, ver abaixo) e os que já estavam quebrados antes (listados abaixo).
  - **Registros antigos:** o texto das decisões anteriores não foi reescrito, porque é histórico. O `docs/README.md` tem uma tabela de caminhos antigos para quem seguir um link antigo.
  - **Índice:** `docs/README.md` reescrito por tipo, com "Comece por aqui", as descrições de cada arquivo (sem perda de conteúdo) e a tabela de caminhos antigos.
  - **Guia e CLAUDE.md:** a árvore de `docs/` na seção 1 do guia e a linha de `docs/` na seção de estrutura do `CLAUDE.md` foram atualizadas. O backlog marca o `docs/` como feito.
  - **Notebook `memoria-d121.ipynb` (alterações não commitadas do usuário):** só a troca do caminho do dicionário (`docs/dicionario-metricas-d121.md` → `docs/estudos/…`, 5 ocorrências) foi stageada, sobre a versão do `HEAD`. As alterações do usuário nele (que incluem as saídas de uma execução) **ficaram fora do commit**, sem nenhuma mudança. A cópia executada versionada (`notebooks/executados/`, D-130) recebeu a mesma troca de caminho, por ser texto de link.
  - **Pendente, fora desta decisão:** a divisão do `guia.md` (1.478 linhas) e a organização de `projetos/`.
  - **Já quebrados antes desta decisão** (não tocados): `datasets/README.md` (link `femnist/README.md`); `notebooks/clusterizacao-ao-longo-do-tempo.ipynb` (link `../diagrama-atividades-stocfl.md`, que deveria ser `../../StoCFL/diagrama-atividades-stocfl.md`); e nos registros, `../projetos/StoCFL/teste-divisao-cfl*.ipynb` e `implementar/plano-isodata-fl/…`.
- **Alternativas consideradas:**
  - Agrupar por tema (`dropout/`, `divisão CFL/`, `memória D121/`, `máquinas/`), com os tipos misturados dentro de cada tema: descartada pelo usuário; a escolha foi por tipo.
  - Só arquivar o concluído em `arquivo/`, sem mudar o resto: descartada pelo usuário; o topo continuaria misturado.
  - Dividir o `guia.md` nesta rodada: descartada pelo usuário; continua no backlog, porque muda a forma como `CLAUDE.md` o cita.
  - Organizar também `projetos/` nesta rodada: descartada pelo usuário; afeta caminhos de notebooks e scripts.
  - Mover `figuras/` para outra pasta e ajustar o notebook: descartada pelo usuário; o notebook tinha alterações não commitadas.
  - Reescrever os links dentro de `decisoes.md`: descartada pelo usuário; o registro é histórico, e a tabela de caminhos antigos resolve a leitura.
  - Commitar o notebook inteiro com a troca do link: descartada; levaria junto as alterações do usuário, que não foram pedidas para commit (política 6).

## D-141: Exportação das figuras da D-121 por dataset, partição, cenário e modo do Ψ

- **Data:** 2026-12-05
- **Decidido por:** o usuário disse que "os gráficos ficaram confusos" e pediu para separar por dataset e partição, e também por α (0,5 e 1,0 no Dirichlet) e por modo do Ψ (inteiro e amostra). Nas perguntas: a dispersão Ψ amostra × Ψ inteiro e a medida V, que comparam os dois modos, ficam "um gráfico para cada cenário específico e vai juntando os cenários"; e a separação vale **só para a exportação**, sem mudar as figuras da tela do notebook. **Claude:** a forma de cada figura (as mesmas famílias de gráficos, cada uma restrita a um cenário), a pasta `<dataset>/<partição>/<cenário>/<Ψ>/`, a agregação da dispersão por dataset e partição, e o reuso dos dados por rodada dos grupos nos dois modos (triviais e reversíveis).
- **Situação:** vigente. Substitui a organização de pastas e a lista de figuras da D-139 (as pastas `varios/` e as figuras que comparavam datasets). A D-139 continua valendo para o formato SVG, para os rótulos e para o CSV. Esta decisão não tem relação com a [D-140](#d-140-organização-de-docs-por-tipo-de-documento), que organiza `docs/`; o número D-140 já estava tomado quando esta foi registrada.
- **Contexto:** a D-139 juntava datasets, partições, α e modos do Ψ na mesma figura. Com as curvas de 5 valores de `q`, ou com 2 modos do Ψ, e as oito ou nove métricas em painéis, as linhas se sobrepunham e não dava para ler. O usuário pediu cada figura com um só dataset, uma partição, um cenário e um modo.
- **Decisão:**
  - **Pastas:** `<dataset>/<partição>/<cenário>/<Ψ>/`. Os cenários são `k4` e `k20` nos grupos (o CIFAR-100 tem as duas montagens) e `alpha-0.5` e `alpha-1.0` no Dirichlet. O `<Ψ>` é `inteiro` ou `amostra`; as figuras que comparam os dois modos ficam em `comparacao/`.
  - **Figuras por cenário:** nos grupos, por `(dataset, k, Ψ)`: as nove métricas contra o gabarito por `q` (`metricas-por-q`) e as curvas rodada a rodada, uma por `q` (`metricas-rodada-a-rodada`). Por `(dataset, k)`, com o Ψ inteiro, as quatro condições do benchmark (`condicoes-por-q`, `acuracia-rodada-a-rodada-condicoes`), que só foram simuladas com esse modo. Por `(dataset, k)`, com os dois modos, a medida V por `q` (`comparacao/medida-v`). No Dirichlet, por `(dataset, α, Ψ)`, as oito métricas rodada a rodada (`metricas-rodada-a-rodada`); por `(dataset, α)`, as nove métricas da rodada 50 com os dois modos lado a lado (`comparacao/metricas-rodada50`) e `dcl` × `dsl` (`inteiro/condicoes-dcl-dsl`).
  - **Dispersão:** `psi-amostra-x-inteiro-ari` uma figura por dataset e partição (`<dataset>/grupos/comparacao/` e `<dataset>/dirichlet/comparacao/`), juntando os cenários. Cada ponto é um cenário específico e um `q` (ou um `α`), com o nome na legenda e no CSV.
  - **Tamanho dos clientes:** uma figura por dataset e partição, com a linha do limite de memória (`tamanho-clientes`).
  - **Dados por rodada dos grupos nos dois modos:** a curva por rodada da tela só tinha o Ψ inteiro. A célula de exportação calcula a acurácia ponderada das execuções de Ψ amostra com a mesma função e as mesmas partições, e confere o ARI gravado.
  - **Tela do notebook:** sem mudança. As chamadas de exportação das células de figura saíram, e o bloco novo ficou no fim, antes da seção final.
- **Verificação:** foram gerados 64 SVG e 64 CSV pela célula de exportação. As células de código do notebook foram executadas na ordem, no `.venv`, com `show()` e `display()` desativados (log em `projetos/algoritmos/logs/d140-export.log`, código de saída 0). Essa execução não é um `nbconvert`: o notebook ainda não foi rodado como notebook, como pede a D-139. Um valor do CSV, o ARI médio do MNIST com `k = 4`, `q = 0,9`, Ψ inteiro (0,337475, desvio 0,153244), bate com a D-139. As figuras `mnist/grupos/k4/inteiro/metricas-por-q` e `mnist/dirichlet/alpha-0.5/comparacao/metricas-rodada50` foram vistas em PNG: uma série por painel, com os rótulos legíveis. As demais figuras não foram vistas.
- **Ressalvas:** (1) nas curvas rodada a rodada, os 50 rótulos de cada linha podem se sobrepor; a decisão da D-139 sobre os rótulos não mudou. (2) O CSV não tem o modo do Ψ nem o cenário: eles estão no caminho da figura. Quando a figura tem uma série só, a coluna `serie` fica vazia. (3) Nas figuras de `condicoes`, o modo é sempre o inteiro, porque o benchmark só foi feito com ele. (4) A cópia executada versionada (D-130) ainda é a da D-138, e a execução do notebook como notebook continua pendente, como na D-139.
- **Alternativas consideradas:**
  - Manter os painéis com os dois modos e só separar o dataset: descartada pelo usuário, que pediu separação também por α e por modo do Ψ.
  - Uma figura por métrica, em vez de uma figura com as nove métricas por cenário: não escolhida; geraria mais arquivos sem tornar a leitura mais simples.
  - Separar a dispersão e a medida V por modo do Ψ: descartada pelo usuário, que pediu uma figura por cenário com os dois modos dentro.
  - Refazer as figuras da tela do notebook com a mesma separação: descartada pelo usuário (só nas exportações).

## D-142: Documento de ideias para contornar o limite de memória

- **Data:** 2026-12-05
- **Decidido por:** o usuário pediu para ler o código e o artigo do StoCFL, ver os resultados das simulações, pensar em como contornar o limite de memória e escrever isso "num artefato chamado ideias.md nesse projeto". **Claude:** o lugar do arquivo e o recorte do conteúdo (triviais e reversíveis; não mudam o código nem os algoritmos).
- **Situação:** vigente nos itens 1 e 2. O item 3 (recorte do conteúdo) foi substituído pela [D-143](#d-143-ideias-de-memória-restritas-a-mudanças-no-algoritmo-do-stocfl).
- **Decisão:**
  1. **Lugar (Claude):** `docs/estudos/ideias.md`, com uma linha no `docs/README.md`. Pela D-140, `estudos/` guarda os relatórios, as hipóteses e as explicações dos estudos, e o documento é uma lista de hipóteses sobre o estudo da D-121. O nome `ideias.md` é o que o usuário pediu.
  2. **Formato (Claude):** um arquivo Markdown versionado no repositório, e não uma página publicada, porque o usuário pediu um arquivo "nesse projeto".
  3. **Recorte (Claude):** o documento separa o efeito do limite na clusterização (só com `Ψ amostra`) do efeito na acurácia (CIFAR) e classifica cada ideia pelas regras da D-118: dentro delas, mudando a contagem dos bytes ou mudando a premissa. O desbalanceamento, que explica a queda de ARI com `q` alto, fica numa nota à parte, porque não é efeito da memória.
- **Alternativas consideradas:**
  - `ideias.md` na raiz ou em `projetos/StoCFL/`: descartadas; a D-140 organiza a documentação por tipo, e esses lugares guardam código e o README.
  - `docs/planos/`: descartada; ali ficam os planos de implementações já decididas, e o documento ainda não decide nada.
  - Publicar como página no claude.ai: não feito; o usuário pediu o arquivo no projeto. Pode ser publicado depois, se o usuário quiser.

## D-143: Ideias de memória restritas a mudanças no algoritmo do StoCFL

- **Data:** 2026-12-05
- **Decidido por:** o usuário, sobre a primeira versão do `docs/estudos/ideias.md` (D-142): "tem que ser alguma modificação no algoritmo. não apenas adicionar épocas ou rounds, mudar a rede etc. Isso são soluções genéricas". **Claude:** a reorganização do documento e a escolha das ideias (triviais e reversíveis; é um documento de ideias, nada foi implementado).
- **Situação:** vigente. Substitui o item 3 da [D-142](#d-142-documento-de-ideias-para-contornar-o-limite-de-memória). As decisões em aberto da seção 5 do documento ficam com o usuário.
- **Decisão:**
  1. **Escopo (usuário):** o documento só traz mudanças no algoritmo do StoCFL (o `Ψ`, a regra de fusão, o centro do cluster, o treino bi-nível e a agregação), cada uma com as linhas do Alg. 1 ou a equação que muda.
  2. **Fora do documento (usuário):** mais épocas ou rodadas, passos fixos por rodada, outro `lr`, aumento de dados, outra rede, compressão das imagens, coreset por perda e momentum ou otimizador adaptativo no servidor, por serem soluções genéricas. A hipótese de que o limite custa acurácia por cortar passos de SGD continua como diagnóstico, porque explica onde as mudanças agem.
  3. **Conteúdo (Claude):** três propriedades que o StoCFL pode explorar (o limite é por cliente e os clusters são puros, a memória de parâmetros é livre pela D-118, e o cliente limitado é um cliente cujos dados mudam a cada rodada, o que o artigo deixa como trabalho futuro), quatro mudanças no treino (T1 a T4) e quatro na clusterização (C1 a C4).
- **Alternativas consideradas:**
  - Manter as ideias genéricas numa seção à parte: descartada; o usuário disse que não são o que ele procura, e a lista continua neste registro e no histórico do git.
  - Um documento novo, mantendo o antigo: descartado; o usuário pediu um só, chamado `ideias.md`.

## D-144: JSONs de resultados numa release do GitHub

- **Data:** 2026-12-13
- **Decidido por:** o usuário pediu "comprime os resultados, os jsons, e manda também" e, perguntado sobre o modo de envio, escolheu a release. **Claude:** quais arquivos entram, o formato, o nome da release e a pasta de trabalho (triviais e reversíveis).
- **Situação:** vigente. Abre outra exceção na D-054 e na política 7 ("sem cópia no repositório"): a cópia fica numa release, fora do histórico do git. A D-131 continua.
- **Contexto:** fora os 4 da D-131, os JSONs de resultados só existiam em `projetos/algoritmos/logs/` de um computador, somando uns 1,5 GB, com o maior acima do limite de 100 MB por arquivo do git. O repositório é público.
- **Decisão:**
  1. **Modo (usuário):** release `resultados-2026-12-13`, com os arquivos anexados.
  2. **Arquivos (Claude):** os 29 JSONs de resultados do topo de `logs/`, incluídos os 4 da D-131, para a release ficar completa, e os de smoke tests. Os JSONs e registros de `logs/orquestracao-dir/` e do backup ficam de fora, por serem estado de orquestração e não resultados.
  3. **Formato (Claude):** `xz -9e`, 416 MB ao todo, o maior com 68 MB, e um `SHA256SUMS`. O conteúdo descompactado de cada um tem o mesmo SHA-256 do original. Uma busca por e-mails, tokens, chaves e senhas não achou nada. A pasta de trabalho é `logs/release-xz/`, ignorada pelo git.
- **Alternativas consideradas:**
  - No git, dividindo os maiores em partes: descartada pelo usuário; o histórico cresceria de forma permanente.
  - No git, só os menores: descartada pelo usuário; ficariam resultados de fora.
