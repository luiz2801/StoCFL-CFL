# A simulação D-127/D-128: novo `lr`/épocas do CIFAR

Guia para o **próximo agente** que assumir este trabalho: o que está sendo simulado, por quê, em que pé está e como consultar. Leia antes de mexer em qualquer coisa. **A simulação terminou em 2026-12-04 15:00** (seção 3); as seções 4 e 5 ficam como referência de como ela rodou.

## 1. O contexto em um parágrafo

O trabalho compara o **StoCFL convencional** (clientes iguais, sem limite de memória, o *benchmark*) com o **StoCFL de memória limitada** (clientes desbalanceados, 520 KiB por cliente), a simulação da D-121. O `Ψ` é a impressão digital de cada cliente, e a clusterização é medida contra um gabarito (ARI e outras métricas). Para comparar também a **acurácia**, o treino precisa convergir, e **no CIFAR ele divergia** (perda de teste `NaN`) com o `lr` ≈ 0,14 e 5 épocas da D-121. A clusterização não é afetada (a partição não depende do treino, D-092), só a acurácia. As simulações das D-127 e D-128 refazem o treino do CIFAR com um `lr`/épocas que não diverge.

## 2. O que está sendo simulado

### As quatro condições

| Sigla | Clientes | Memória | Papel |
|---|---|---|---|
| **bsl** | balanceados (225 imagens) | sem limite | StoCFL convencional: o **benchmark** |
| **dcl** | desbalanceados (50 a 400 imagens) | com limite (520 KiB, metade para imagens) | StoCFL de memória limitada: a D-121 |
| dsl | desbalanceados | sem limite | controle: efeito do desbalanceamento |
| bcl | balanceados | com limite | controle: efeito do limite de memória |

Todas com `n` = 100 clientes, 50 rodadas de treino, `Ψ` inteiro (e amostra, só no `dcl` e no `bcl`), 4 seeds (0 a 3), grupos de classes (`q` = 0,5 a 0,9; CIFAR-10 e CIFAR-100 com `k` = 4, CIFAR-100 também com `k` = 20) e Dirichlet (`α` = 0,5 e 1,0; só `dcl` e `dsl`). O `τ` de cada simulação é o do Monte Carlo da D-121/D-124 e **não é refeito**.

### D-127 (concluída em 2026-12-02)

Novo Monte Carlo de `lr`/épocas (40 pares da D-121, no `dsl`, seed 0) e re-simulação das **408** simulações do CIFAR das 4 condições, com **um par por dataset** e mesmos `τ`, dados e máquinas. Resultado: CIFAR-100 limpo (`lr` 0,01995, 5 épocas, nenhuma divergência em 264). **CIFAR-10 (`lr` 0,09091, 5 épocas) ainda divergiu em 24 simulações:** 17 de 20 do `bsl` e 7 de 28 do `dsl`; `dcl` e `bcl`, nenhuma. O par fora escolhido com uma só seed.

### D-128 (concluída em 2026-12-04)

Refaz **só as 24 simulações do CIFAR-10 que divergiram** (ids em `memoria-lr2/divergentes.json`), com um par novo, em duas fases:

1. **Fase `lr` (Monte Carlo reduzido):** 12 pares candidatos (`CANDIDATOS` em `comum.py`: os melhores válidos da D-127 depois do par 6) × 10 cenários = **120 execuções**: 8 do `bsl` em grupos (`q` 0,5 e 0,9, `k` = 4, seeds 0 a 3) e 2 do `dsl` em Dirichlet `α` = 0,5 (seeds 2 e 3). Um par com perda não finita em **qualquer** execução é descartado; entre os válidos, vale o de maior nota (média de acurácia, precisão e F1 ponderados nas rodadas 10 a 50); empate, o de menor índice. O vigia escolhe sozinho (`relatorio.py escolher`) e grava `treino-escolhido.json`. **Se nenhum par for válido**, grava `sem-par-cifar.json` e as simulações esperam uma decisão do usuário.
2. **Fase `fin`:** as 24 simulações, com o par escolhido, na **máquina da simulação original** (política 9). A partição tem de sair igual à original, rodada a rodada, e a conferência verifica.

As outras 25 simulações do `dsl`/`bsl` do CIFAR-10 ficam com o `lr` da D-127. Então, no fim, o `dsl` e o `bsl` do CIFAR-10 terão **dois `lr`** (o notebook avisa).

### Máquinas (política 9: máquina fixa por job)

| Máquina | Acesso | Concorrência | Observação |
|---|---|---|---|
| local (RTX A4000) | esta máquina | 6 jobs | |
| esdras (RTX 2070 SUPER) | `esdras@10.126.1.150` | 3 jobs | a mais lenta; tem 14 das 24 simulações |
| gercomiot (RTX 5060 Ti) | `luiz@10.126.1.169` | 6 jobs (14.500 MiB) | liberada pelo usuário para monopolizar; já esteve limitada a 1 job por causa de um processo de outro usuário (`prinako`) na GPU |

O plano está em `plano.json` (job → máquina); `plano-original.json` guarda o anterior, e o campo `trocas` do `plano.json` lista os 32 jobs do Monte Carlo movidos da gercomiot para a local e a esdras (usuário aprovou). **Não mude o plano sem perguntar.** Ambiente (GPU, driver, versões): [maquinas.html](../paginas/maquinas.html).

## 3. Estado: concluída

Em 2026-12-04, depois da volta das remotas (~12:40):

- **Monte Carlo:** terminou às 13:05. Às 13:10 o vigia escolheu o **par 35** (`lr` 0,05274, 5 épocas, nota 0,637; 11 dos 12 pares válidos) e o gravou em `treino-escolhido.json`.
- **Simulações refeitas:** as 24 rodaram das 13:11 às ~14:55, e **nenhuma divergiu**. A acurácia média na rodada 50 foi de 0,158 (D-127) para 0,617 no `bsl` e de 0,230 para 0,578 no `dsl`.
- **Fim:** às 15:00 o vigia gravou `projetos/algoritmos/logs/resultados-cifar-lr-d128.json.gz`, `relatorio-lr2.txt` e `conferir-lr2.txt` (`conferir.rc` = 0: partição igual à original nas 144 execuções, 0 erros), criou `vigia.feito` e saiu do `crontab`.

**O que já deu errado (para não repetir):**

- O primeiro teste do fluxo travou ~20 h sem ninguém notar (plano completo copiado para a pasta de teste); hoje o `encadear.sh` tem prazo de 2 h para o teste. **Confira o início de toda rodada logo depois de lançar.**
- Um processo de outro usuário ocupava 12,5 GB da GPU da gercomiot e fez 10 jobs estourarem a memória (foram para a local, como manda a política 9).
- **Faltou luz** em 2026-12-03 ~16h e em 2026-12-04 ~12h: a local desligou de forma abrupta e a esdras e a gercomiot **não religam sozinhas**. O vigia retoma tudo sozinho assim que as máquinas voltam e respondem.

## 4. Como consultar

Tudo em `projetos/algoritmos/logs/orquestracao-dir/memoria-lr2/` (a pasta `logs/` não é versionada). Nas remotas, a mesma pasta fica em `/home/esdras/stocfl-remoto/memoria-lr2/` e `/home/luiz/stocfl-remoto/memoria-lr2/`.

```bash
cd projetos/algoritmos/logs/orquestracao-dir/memoria-lr2
date; crontab -l | grep memoria-lr2          # o vigia deve estar no cron (a menos que vigia.feito exista)
tail -5 vigia.log                            # o que o vigia fez; erros de rsync/ssh com a remota fora são normais
ls | grep -E "treino|sem-par|feito|lancado"  # treino-escolhido.json = par escolhido; vigia.feito = acabou
for h in 10.126.1.150 10.126.1.169; do ping -c1 -W2 $h >/dev/null && echo "$h ok" || echo "$h FORA"; done
ps aux | grep executar_pipeline | grep -v grep | wc -l   # jobs rodando na local
```

Contagem de progresso (o registro é um `.jsonl`, uma linha por evento; vale o último evento de cada job; o das remotas é copiado pelo vigia para `remotas/<maq>/`):

```python
import json, comum as c           # rodar dentro de memoria-lr2/
ok = set()
for p in ('registro-local.jsonl', 'remotas/esdras/registro-esdras.jsonl', 'remotas/gercomiot/registro-gercomiot.jsonl'):
    for l in open(p):
        x = json.loads(l)
        if x['estado'] == 'ok': ok.add(x['id'])
print('lr', len([j for j in c.jobs_lr() if j['id'] in ok]), '/120 | fin', len([j for j in c.jobs_fin() if j['id'] in ok]), '/24')
```

Estados de um job no registro: `rodando`, `ok`, `repetir`, `falhou`, `oom` (estourou a memória numa remota e vai para a local). Para ver as máquinas remotas ao vivo, use o helper `../ssh-maq.sh <esdras|gercomiot> "<comando>"` (ele cuida da autenticação; nunca copie credenciais para documentos). Os logs de cada orquestrador são `orquestrar-<maq>.log`; cada job tem a pasta `pastas/<maq>/<id>/` com `comando.txt`, `saida.txt` e a execução.

## 5. Como a execução está montada (políticas 8 e 9)

- **Independente da sessão:** `vigia.sh` roda pelo `cron` (`*/10` e `@reboot`), sob `flock`; relança o orquestrador da local e, por `ssh`, os das remotas (`rodar.sh`), traz registros e pastas por `rsync`, escolhe o par e, no fim, gera JSON, relatório e conferência. `orquestrar.py <maq>` roda os jobs da máquina, retoma do registro (pula os `ok`, refaz os que estavam `rodando`) e encerra jobs órfãos ao reiniciar.
- **Reiniciar um orquestrador** (por exemplo, depois de mudar `comum.py` ou `plano.json`, que são lidos só ao iniciar): mate-o por um padrão **ancorado** (`pgrep -f "^<caminho do python> orquestrar.py <maq>"`); um `pkill -f` solto casa também com o próprio shell do `ssh` e derruba a conexão. Na local: `setsid nohup .venv/bin/python orquestrar.py local < /dev/null >> orquestrar-local.stdout 2>&1 &`. Nas remotas: `bash rodar.sh <maq>` com `setsid nohup`. Mudou o código ou os scripts? `implantar.sh` leva para as remotas (e confere que o código do StoCFL é o mesmo).
- **Modo de teste:** copiar os scripts para uma pasta com sufixo `-teste` roda uma versão reduzida (3 rodadas); o `plano.json` do teste tem de ser gerado já reduzido.
- **Memória da GPU:** cada job reserva `MEMORIA_JOB` (CIFAR-10: 1.000 MiB) dentro do orçamento da máquina; um job que estoura a memória numa remota vai para a local (substituta fixa, política 9).

## 6. Depois do fim: o que foi feito e o que falta

1. **Feito (2026-12-04).** Ler `relatorio-lr2.txt` e `conferir-lr2.txt` (a conferência deve dar 0 erros e partição igual à original nas 24 simulações). Veja **quantas ainda divergiram** e se o par escolhido está na borda do intervalo.
2. **Feito (2026-12-04, D-129).** **Notebook:** reexecutar `notebooks/clusterizacao/memoria-d121.ipynb`. A seção final do benchmark (D-129) lê `resultados-cifar-lr-d128.json.gz` sozinha e troca as 24 simulações; depois, refazer a leitura do CIFAR-10 nessa seção (hoje ela diz que a acurácia do `dsl`/`bsl` do CIFAR-10 espera a D-128). Versione o notebook sem saídas e guarde a cópia executada em `logs/notebooks-executados/`.
3. **Feito (2026-12-04).** Atualizar a documentação (guia, `decisoes.md`, [artigo-memoria-d121.md](../estudos/artigo-memoria-d121.md), que ganhou a seção 6.5 com a comparação).
4. **Falta. Apagar os logs (política 7), só com o usuário:** liste antes os caminhos e confira que cada um consta no JSON. Candidatos: `orquestracao-dir/memoria/pastas` (D-121, ~29 GB), `memoria-controle/pastas` (D-124, ~28 GB), `memoria-lr/pastas` (D-127, ~2,9 GB), `memoria-lr2/pastas` (D-128), as pastas `remotas`, as cópias nas máquinas remotas e os arquivos das pastas `-teste`. Não apague `datasets/` nem os JSONs.
5. Commits atômicos, em português; **nada de `git push`** sem pedido (há vários commits locais ainda sem push).

## 7. Onde está o resto

| O quê | Onde |
|---|---|
| Decisões e o que deu errado, em ordem | [decisoes.md](../decisoes.md): D-121 (memória limitada), D-124 (controles), D-127 (divergência e re-simulação), D-128 (esta rodada, com as trocas de máquina e as quedas), D-129 (notebook do benchmark) |
| Artigo sobre a D-121 | [artigo-memoria-d121.md](../estudos/artigo-memoria-d121.md) |
| Métricas (o que cada uma mede e o sentido de "melhor") | [dicionario-metricas-d121.md](../estudos/dicionario-metricas-d121.md) |
| Notebook | `projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb` (README em `notebooks/README.md`) |
| JSONs de resultado (em `projetos/algoritmos/logs/`) | `resultados-memoria-d121.json.gz` (D-121), `resultados-controle-d121.json.gz` (D-124), `resultados-cifar-lr-d127.json.gz` (D-127), `resultados-cifar-lr-d128.json.gz` (D-128, quando existir) |
| Máquinas | [maquinas.html](../paginas/maquinas.html) |

## 8. O que não fazer

- Não faça `git push`, não reescreva o histórico e não apague logs sem listar os caminhos e perguntar.
- Não mexa no processo de outro usuário nas GPUs (a gercomiot já teve um).
- Não mude o plano de máquinas nem o par escolhido sem perguntar (política 9; o par é escolhido pelas regras acima).
- Decisões vão para [decisoes.md](../decisoes.md) na hora, e as perguntas ao usuário seguem o `CLAUDE.md` da raiz.
