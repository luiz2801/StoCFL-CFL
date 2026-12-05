# docs

Material de referência do repositório, organizado por tipo de documento. Cada pasta tem um papel só, e o que está no topo é o que se consulta mais.

## Comece por aqui

1. [guia.md](guia.md): o guia técnico. Leia a seção 1 para ver a estrutura do repositório.
2. Para entender os algoritmos, leia as seções 3.1 (CFL) e 4.1 (StoCFL). Antes de rodar ou modificar o código, leia os bugs conhecidos: seções 3.7 (CFL) e 4.12 (StoCFL).
3. [decisoes.md](decisoes.md): o registro de cada decisão, com as alternativas e o motivo. Para saber por que algo está como está, procure aqui.

## Estrutura

```
docs/
├── README.md, guia.md, decisoes.md, backlog.md   # o essencial, no topo
├── artigos/      # os PDFs dos dois artigos (CFL e StoCFL)
├── estudos/      # relatórios, hipótese e explicações dos estudos já feitos
├── planos/       # planos das implementações (já feitas)
├── operacao/     # guia para quem vai rodar ou retomar uma simulação
├── paginas/      # fontes HTML das páginas publicadas
├── resultados/   # resultados antigos em JSON compactado
└── figuras/      # gráficos do notebook memoria-d121, em SVG
```

## Essencial

| Arquivo | Descrição |
|---|---|
| [guia.md](guia.md) | Guia técnico do CFL e do StoCFL: o que cada função faz, fluxo de execução, variáveis, bugs conhecidos, como rodar e mapa entre artigo e código. |
| [decisoes.md](decisoes.md) | Registro das decisões tomadas sobre o repositório, com as alternativas consideradas e o motivo de cada escolha. |
| [backlog.md](backlog.md) | Trabalho aprovado para mais tarde: recursos que os artigos descrevem e o código ainda não tem, e a organização geral do projeto. |

## Artigos

| Arquivo | Descrição |
|---|---|
| [StoCFL.pdf](artigos/StoCFL.pdf) | Artigo do StoCFL: Zeng et al., *StoCFL: A stochastically clustered federated learning framework for Non-IID data with dynamic client participation*, Neural Networks, 2025 (arXiv:2303.00897). |
| [Clustered_Federated_Learning_Model-Agnostic_Distributed_Multitask_Optimization_Under_Privacy_Constraints.pdf](artigos/Clustered_Federated_Learning_Model-Agnostic_Distributed_Multitask_Optimization_Under_Privacy_Constraints.pdf) | Artigo do CFL: Sattler, Müller e Samek, IEEE TNNLS, 2021 (arXiv:1910.01991). |

## Estudos

| Arquivo | Descrição |
|---|---|
| [artigo-memoria-d121.md](estudos/artigo-memoria-d121.md) | Artigo sobre a simulação do StoCFL com clientes desbalanceados e memória limitada (D-118 a D-122), escrito para quem conhece aprendizado federado e não o código: o cenário, as variáveis, a metodologia em três fases (Monte Carlo do `τ`, Monte Carlo de `lr` e épocas, simulação), as métricas, os resultados do notebook `memoria-d121.ipynb` e as limitações. |
| [dicionario-metricas-d121.md](estudos/dicionario-metricas-d121.md) | Dicionário das métricas do notebook `memoria-d121.ipynb` (D-125): o que cada métrica de clusterização e de aprendizado mede, a faixa, **o sentido de "melhor"** (maior, menor ou o valor certo `k`), os casos extremos (tudo num cluster e cada cliente sozinho) e as leituras combinadas. Conferido contra o JSON da D-121. |
| [ideias.md](estudos/ideias.md) | Ideias de **mudanças no algoritmo do StoCFL** para contornar o limite de memória (D-142, revisto na D-143), a partir do artigo, do código e dos resultados das D-121, D-124, D-127 e D-128. Parte de três propriedades: o limite é por cliente e o cluster (puro) não tem limite; a memória de parâmetros é livre; e o cliente limitado é um cliente cujos dados mudam a cada rodada. Propõe mudanças no treino bi-nível (cadeia dentro do cluster com o global em paralelo, `λ` ligado ao orçamento, memória de gradientes, amostragem coordenada pelo cluster) e na clusterização (`Ψ` reobservado com saída do cluster, centro pela soma dos gradientes, fusão com margem de confiança, inferência para os `Ψ` ruidosos), com as linhas do Alg. 1 que cada uma muda, uma ordem de testes e as decisões em aberto. Nada foi implementado nem testado. |
| [relatorio-m-k-tau.md](estudos/relatorio-m-k-tau.md) | Relatório da relação entre `m` (fração de clientes por rodada), `k` (grupos reais) e `τ` (limiar de cosseno) na clusterização do StoCFL, com os resultados do notebook `notebooks/fracao-clientes.ipynb` (`n = 240`, `k` = 4, 8 e 16). |
| [relatorio-dropout.md](estudos/relatorio-dropout.md) | Relatório do efeito do dropout com retorno no StoCFL, com as duas grades: a de clusterização em Rotated MNIST (`notebooks/dropout/clusterizacao.ipynb`, 120 execuções) e a de aprendizado com rótulos Dirichlet (`notebooks/dropout/treino.ipynb`, 240 execuções). |
| [hipotese-stocfl-divisao-cfl.md](estudos/hipotese-stocfl-divisao-cfl.md) | Hipótese de dividir com o CFL de Sattler os clusters do StoCFL cujos membros têm cosseno incompatível (A~B e B~C, mas A≁C) e depois continuar o StoCFL. Traz por que o StoCFL encadeia, as duas leituras da ideia (estática, sobre o `Ψ`, e dinâmica, sobre as atualizações), os contrapontos, uma simulação sem treino sobre os `Ψ` guardados (a versão estática corrige o encadeamento abaixo da janela de `τ`, mas oscila sem memória e equivale a trocar a regra de fusão), as limitações, como testar e as decisões em aberto (D-057). A versão dinâmica tem o cenário `stocfl_cfl_tardio` do pipeline (era o script experimental `StoCFL-FCC+CFL-split.py`, D-058; D-103). Nos smoke tests (seção 13, D-059), o CFL separou os clusters encadeados entre as rotações; sem memória, os clientes separados voltaram ao mesmo cluster quando o cosseno entre os centros passava de `τ`; e recalcular o `Ψ` no modelo global treinado impediu a volta. |
| [cenarios-divisao-cfl.md](estudos/cenarios-divisao-cfl.md) | Explicação dos três cenários dos smoke tests da divisão pelo CFL (tudo fundido, um encadeamento e controle), nos grupos de classes e na rotação: como o `τ` de cada um foi escolhido, como o StoCFL erra, o que o CFL faz, se as partes voltam e a acurácia de cada variante (D-063). |

## Planos

Os planos das implementações. Os dois abaixo já foram implementados e executados; ficam como registro do que foi decidido e por quê.

| Arquivo | Descrição |
|---|---|
| [plano-dropout-stocfl.md](planos/plano-dropout-stocfl.md) | Plano da implementação de dropout com retorno no StoCFL (branch `dropout-stocfl`): por que não basta variar `m`, o processo de disponibilidade, as mudanças no código, os testes e a documentação a atualizar. Traz as decisões tomadas (D-032). Implementados os passos 1 a 4 (módulo `availability.py`, hoje `disponibilidade.py`; testes; `StoCFL-FCC+CFL.py`, hoje o `ServidorStoCFL`; e o notebook `projetos/algoritmos/notebooks/dropout/clusterizacao.ipynb`) e a grade completa do notebook (120 execuções, 2026-11-09, D-037); os outros dois scripts nunca receberam o dropout e foram removidos na D-103. |
| [plano-dropout-treino-stocfl.md](planos/plano-dropout-treino-stocfl.md) | Plano da simulação do dropout com retorno em ambiente de aprendizado federado (`--train 1`), continuação do teste só de clusterização: MNIST non-IID por Dirichlet nos rótulos (`α` = 0.5 e 1.0, sem rotação), `n = 240`, 10 seeds, `m` = 100% e 50%, sem dropout e com `d` = 0,05 e 0,1, 50 rodadas (120 execuções) e `τ` escolhido por uma varredura. O algoritmo não recebe o nº de clusters. Traz a calibração de tempo, como o D-PRIDE faz o non-IID, o que se mediu do efeito dele na clusterização do StoCFL, as mudanças de código, as métricas, os passos, a verificação e as pendências (D-043 e D-044). Passos 2 e 3 feitos (particionador Dirichlet, `--dirichlet_alpha` e recall por classe, D-045; `τ = 0.84683` escolhido por Monte Carlo, D-046) 4 e 5 (notebook `notebooks/dropout/treino.ipynb` e smoke test, D-047 e D-048); depois, o cache de lotes do trainer (D-049), a sensibilidade ao gabarito e o segundo `τ`, 0.8 (D-050, D-051); a grade de 240 execuções foi executada de 2026-11-10 a 12, com os resultados no guia, 4.11 (D-055). |

## Operação

| Arquivo | Descrição |
|---|---|
| [simulacao-d128.md](operacao/simulacao-d128.md) | Guia para o próximo agente sobre a simulação das D-127 e D-128 (novo `lr`/épocas do CIFAR, que divergia, e re-simulação das 24 simulações do CIFAR-10 que ainda divergiram; concluída em 2026-12-04): as quatro condições (`bsl`, `dcl`, `dsl`, `bcl`), as fases, as máquinas, o estado, **como consultar** o andamento, o que já deu errado, o que fazer ao terminar e o que não fazer. |

## Páginas

Fontes HTML das páginas publicadas no claude.ai. Para atualizar a página, edite o arquivo e publique de novo.

| Arquivo | Descrição |
|---|---|
| [metricas-clusterizacao.html](paginas/metricas-clusterizacao.html) | Fonte da página [Métricas contra o gabarito](https://claude.ai/artifact/Nif6xaS9B7t7V19JXCHGAJ): esquema de como o `q` e o `τ` levam à mistura ou à fragmentação de grupos, o que o nº de clusters, a pureza, a completude, o ARI e os pares medem, e o que cada combinação significa, com uma execução real de cada caso (D-110). |
| [maquinas.html](paginas/maquinas.html) | Fonte da página [Máquinas das simulações](https://claude.ai/artifact/VVMQLAijEnj9ekFLEXnvJJ): hardware, ambiente e desempenho de cada máquina, e a regra de determinismo entre máquinas (D-078). |

## Resultados e figuras

| Pasta | Descrição |
|---|---|
| [resultados/](resultados/README.md) | Resultados antigos das execuções do StoCFL em JSON compactado (desde a D-054 os novos ficam só em `logs/`, fora do git): a grade do teste de dropout, o teste de `m` e da busca de `τ` e o Monte Carlo sobre `τ` com rótulos Dirichlet, guardados depois que os logs foram apagados (D-040, D-041). |
| [figuras/memoria-d121/](figuras/memoria-d121/README.md) | As 64 figuras do notebook `memoria-d121.ipynb` em SVG, com o valor em cima de cada ponto, e um CSV com os números de cada uma, separadas por dataset, partição, cenário (`k` ou `α`) e modo do `Ψ` (D-139 e D-141). |

## Fora de docs/

- [../projetos/algoritmos/notebooks/clusterizacao-ao-longo-do-tempo.ipynb](../projetos/algoritmos/notebooks/clusterizacao-ao-longo-do-tempo.ipynb): notebook com dois diagramas Mermaid ilustrativos, o StoCFL unindo clusters (K = N diminui) e o CFL dividindo um cluster (K = 1 aumenta). Movido de `docs/` para os notebooks do StoCFL (D-085). Desenha com `mermaid.js` via CDN, então precisa de internet.

## Caminhos antigos

Até a D-140 os arquivos estavam todos no topo de `docs/`. Se um link ou um registro antigo apontar para um caminho da esquerda, o arquivo está na direita. Os registros em [decisoes.md](decisoes.md) não foram reescritos e ainda citam os caminhos antigos.

| Caminho antigo | Caminho atual |
|---|---|
| `docs/StoCFL.pdf` | `docs/artigos/StoCFL.pdf` |
| `docs/Clustered_Federated_Learning_…pdf` | `docs/artigos/Clustered_Federated_Learning_…pdf` |
| `docs/artigo-memoria-d121.md` | `docs/estudos/artigo-memoria-d121.md` |
| `docs/dicionario-metricas-d121.md` | `docs/estudos/dicionario-metricas-d121.md` |
| `docs/relatorio-m-k-tau.md` | `docs/estudos/relatorio-m-k-tau.md` |
| `docs/relatorio-dropout.md` | `docs/estudos/relatorio-dropout.md` |
| `docs/hipotese-stocfl-divisao-cfl.md` | `docs/estudos/hipotese-stocfl-divisao-cfl.md` |
| `docs/cenarios-divisao-cfl.md` | `docs/estudos/cenarios-divisao-cfl.md` |
| `docs/plano-dropout-stocfl.md` | `docs/planos/plano-dropout-stocfl.md` |
| `docs/plano-dropout-treino-stocfl.md` | `docs/planos/plano-dropout-treino-stocfl.md` |
| `docs/simulacao-d128.md` | `docs/operacao/simulacao-d128.md` |
| `docs/maquinas.html` | `docs/paginas/maquinas.html` |
| `docs/metricas-clusterizacao.html` | `docs/paginas/metricas-clusterizacao.html` |

Os caminhos no guia são relativos a `projetos/`.
