# resultados

Resultados das execuções do StoCFL em JSON compactado (`gzip -9 -n`), guardados depois que os logs de cada execução foram apagados para liberar disco (D-039, D-040, D-041 em [decisoes.md](../decisoes.md)). **Desde 2026-11-11 nenhum JSON novo vem para cá** ([D-054](../decisoes.md)): pela política 7 do [CLAUDE.md](../../CLAUDE.md), o JSON de cada simulação fica compactado só em `logs/` do subprojeto, fora do git (por exemplo `projetos/algoritmos/logs/resultados-dropout-treino.json.gz`). Os três arquivos abaixo foram versionados antes disso e continuam aqui. A descrição e a leitura dos números estão no [guia técnico](../guia.md), seção 4.11.

| Arquivo | Tamanho | O que tem |
|---|---|---|
| [resultados-dropout.json.gz](resultados-dropout.json.gz) | 0,8 MB (13 MB descompactado) | A grade de 120 execuções do `notebooks/dropout/clusterizacao.ipynb` (2026-11-09): 2 `k` × 2 `m` × 3 cenários × 10 seeds. Por execução, as métricas, o cluster de cada cliente em cada rodada, os sorteados, os indisponíveis e os cossenos entre clusters da última rodada; mais as tabelas de resumo, o Wilcoxon e as matrizes de confusão. |
| [resultados-varredura-tau-dirichlet.json.gz](resultados-varredura-tau-dirichlet.json.gz) | 7,3 MB (29 MB descompactado) | O Monte Carlo sobre `τ` do `notebooks/varredura-tau-dirichlet.ipynb` (2026-11-10, D-046): por `(α, seed)`, a matriz de cossenos entre os 240 clientes (`G`, float64), os histogramas de rótulos e o gabarito; os sorteios e os indisponíveis por rodada de cada `(seed, m, d)`; as 48.000 linhas do Monte Carlo (400 `τ` × 120 combinações); e as 9 execuções de validação do simulador, com a partição real de cada rodada; desde a D-050, também a sensibilidade ao gabarito (4 variantes, o gabarito de cada uma e o ARI de cada linha do Monte Carlo contra elas) e o regime dos dois `τ` da grade. |
| [resultados-fracao-clientes.json.gz](resultados-fracao-clientes.json.gz) | 3,9 MB (23 MB descompactado) | As 153 execuções do `notebooks/fracao-clientes.ipynb` (teste de `m` e busca de `τ`, 2026-11-05 e 06): métricas, clusters e sorteados por rodada, cossenos, e a matriz de cossenos entre clientes da rodada 0 para cada `n` e `k`. |

## Como usar

Os notebooks leem `projetos/algoritmos/logs/`, que o git ignora. Para restaurar um arquivo, a partir da raiz do repositório:

```
gunzip -c docs/resultados/resultados-dropout.json.gz > projetos/algoritmos/logs/resultados-dropout.json
```

Com ele no lugar, o `notebooks/dropout/clusterizacao.ipynb` replota sem nenhum log (`DADOS_JSON = True` na célula 1). O `notebooks/varredura-tau-dirichlet.ipynb` também (`DADOS_JSON = True`). O `notebooks/fracao-clientes.ipynb` ainda não lê o JSON. Para ler direto em Python: `json.load(gzip.open("docs/resultados/resultados-fracao-clientes.json.gz"))`.
