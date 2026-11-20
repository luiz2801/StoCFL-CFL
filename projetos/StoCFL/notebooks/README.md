# notebooks

Os notebooks do StoCFL, agrupados por estudo (D-085). Todos acham a pasta do StoCFL sozinhos, subindo a partir da pasta de trabalho, e passam a trabalhar nela. Assim, rodam abertos desta pasta, da raiz do repositório ou de `logs/notebooks-executados/`, e os caminhos `logs/` e `datasets/` continuam relativos a `projetos/StoCFL/`. O kernel é o `.venv` da raiz.

Os notebooks são versionados sem saídas. As cópias executadas, com as figuras, ficam em `logs/notebooks-executados/<estudo>-<nome>-executado.ipynb`, fora do git. Quem tem um JSON de resultados replota em segundos com `DADOS_JSON = True`, sem rodar nenhuma simulação (política 7).

| Notebook | O que faz | Resultados | Decisões |
|---|---|---|---|
| [divisao-cfl/grade-mnist.ipynb](divisao-cfl/grade-mnist.ipynb) | Grade da divisão pelo CFL no MNIST com rótulos Dirichlet: 2 `α` × 2 `τ` × 4 variantes × 5 seeds. Lê os logs da grade ou o JSON. | `logs/resultados-divisao-cfl-dirichlet.json.gz` | D-064 a D-067 |
| [divisao-cfl/grade-cifar100.ipynb](divisao-cfl/grade-cifar100.ipynb) | A mesma grade no CIFAR-100, com 5 seeds, lida só dos três JSONs. | `logs/resultados-divisao-cfl-cifar100.json.gz`, `resultados-eps-cifar100.json.gz` e `resultados-seeds34-cifar100.json.gz` | D-072, D-073, D-083, D-084 |
| [divisao-cfl/convergencia-cifar100.ipynb](divisao-cfl/convergencia-cifar100.ipynb) | Smoke test da convergência do `reanchor` no CIFAR-100 (seed 0, 4 cenários): 100 rodadas com 5 épocas (divergiu), 100 com 3 e 200 com 3, e o `nosplit` com 200. Nota de 10 em 10 rodadas, diferença `reanchor` − `nosplit` e os disparos que os 40 pares de `ε` da D-073 teriam nas rodadas finais, lidos só dos JSONs. | `logs/resultados-conv100-cifar100.json.gz`, `resultados-conv100e3-cifar100.json.gz`, `resultados-conv200-cifar100.json.gz`, `resultados-conv200ns-cifar100.json.gz` (opcional) e `resultados-eps-cifar100.json.gz` | D-086 a D-090 |
| [divisao-cfl/centro-atrai.ipynb](divisao-cfl/centro-atrai.ipynb) | Mini cenário determinístico da hipótese 3.3 (o centro atrai), sem treino nem dados. | Nenhum: é determinístico | D-070 |
| [dropout/clusterizacao.ipynb](dropout/clusterizacao.ipynb) | Efeito do dropout com retorno na clusterização (Rotated MNIST, `--train 0`), em 120 execuções. | `logs/resultados-dropout.json` (cópia em `docs/resultados/`) | D-035 a D-041 |
| [dropout/treino.ipynb](dropout/treino.ipynb) | Efeito do dropout no aprendizado com rótulos Dirichlet (`--train 1`), em 240 execuções. | `logs/resultados-dropout-treino.json.gz` | D-043 a D-055 |
| [varredura-tau-dirichlet.ipynb](varredura-tau-dirichlet.ipynb) | Escolha de `τ` por Monte Carlo com rótulos Dirichlet. | `logs/resultados-varredura-tau-dirichlet.json` (cópia em `docs/resultados/`) | D-046 |
| [fracao-clientes.ipynb](fracao-clientes.ipynb) | Efeito da fração de clientes por rodada (`m`) e busca de `τ` (Rotated MNIST). **Não tem modo JSON**: executar as células relança as execuções. | `logs/resultados-fracao-clientes.json` (cópia em `docs/resultados/`) | D-024, D-029, D-040 |
| [clusterizacao-ao-longo-do-tempo.ipynb](clusterizacao-ao-longo-do-tempo.ipynb) | Dois diagramas Mermaid ilustrativos: o StoCFL unindo clusters e o CFL dividindo um cluster. Precisa de internet (`mermaid.js` via CDN). | Nenhum | — |
