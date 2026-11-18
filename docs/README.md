# docs

Material de referência do repositório: os artigos dos dois algoritmos de aprendizado federado com clusterização e o guia técnico que explica o código.

## Conteúdo

| Arquivo | Descrição |
|---|---|
| [StoCFL.pdf](StoCFL.pdf) | Artigo do StoCFL: Zeng et al., *StoCFL: A stochastically clustered federated learning framework for Non-IID data with dynamic client participation*, Neural Networks, 2025 (arXiv:2303.00897). |
| [Clustered_Federated_Learning_Model-Agnostic_Distributed_Multitask_Optimization_Under_Privacy_Constraints.pdf](Clustered_Federated_Learning_Model-Agnostic_Distributed_Multitask_Optimization_Under_Privacy_Constraints.pdf) | Artigo do CFL: Sattler, Müller e Samek, IEEE TNNLS, 2021 (arXiv:1910.01991). |
| [guia.md](guia.md) | Guia técnico do CFL e do StoCFL: o que cada função faz, fluxo de execução, variáveis, bugs conhecidos, como rodar e mapa entre artigo e código. |
| [../isodata.pdf](../isodata.pdf) | Artigo do ISODATA: Ball & Hall, *ISODATA, A Novel Method of Data Analysis and Pattern Classification*, 1965. Está na raiz do repositório, fora de `docs/`. |
| [implementar/](implementar/README.md) | Diretório de planejamento com os documentos de crítica, guia técnico do ISODATA (código existente), e as propostas ainda não implementadas de especificação, diagramas e arquitetura do ISODATA-FL. O [plano modular](implementar/plano-isodata-fl/README.md) é a proposta mais recente. |
| [clusterizacao-ao-longo-do-tempo.ipynb](clusterizacao-ao-longo-do-tempo.ipynb) | Notebook com dois diagramas Mermaid ilustrativos: o StoCFL unindo clusters (K = N diminui) e o CFL dividindo um cluster (K = 1 aumenta). Desenha com `mermaid.js` via CDN, então precisa de internet. |
| [relatorio-m-k-tau.md](relatorio-m-k-tau.md) | Relatório da relação entre `m` (fração de clientes por rodada), `k` (grupos reais) e `τ` (limiar de cosseno) na clusterização do StoCFL, com os resultados do notebook `teste-fracao-clientes.ipynb` (`n = 240`, `k` = 4, 8 e 16). |
| [relatorio-dropout.md](relatorio-dropout.md) | Relatório do efeito do dropout com retorno no StoCFL, com as duas grades: a de clusterização em Rotated MNIST (`teste-dropout.ipynb`, 120 execuções) e a de aprendizado com rótulos Dirichlet (`teste-dropout-treino.ipynb`, 240 execuções). |
| [hipotese-stocfl-divisao-cfl.md](hipotese-stocfl-divisao-cfl.md) | Hipótese de dividir com o CFL de Sattler os clusters do StoCFL cujos membros têm cosseno incompatível (A~B e B~C, mas A≁C) e depois continuar o StoCFL. Traz por que o StoCFL encadeia, as duas leituras da ideia (estática, sobre o `Ψ`, e dinâmica, sobre as atualizações), os contrapontos, uma simulação sem treino sobre os `Ψ` guardados (a versão estática corrige o encadeamento abaixo da janela de `τ`, mas oscila sem memória e equivale a trocar a regra de fusão), as limitações, como testar e as decisões em aberto (D-057). A versão dinâmica tem um script experimental, `StoCFL-FCC+CFL-split.py` (D-058). Nos smoke tests (seção 13, D-059), o CFL separou os clusters encadeados entre as rotações; sem memória, os clientes separados voltaram ao mesmo cluster quando o cosseno entre os centros passava de `τ`; e recalcular o `Ψ` no modelo global treinado impediu a volta. |
| [cenarios-divisao-cfl.md](cenarios-divisao-cfl.md) | Explicação dos três cenários dos smoke tests da divisão pelo CFL (tudo fundido, um encadeamento e controle), nos grupos de classes e na rotação: como o `τ` de cada um foi escolhido, como o StoCFL erra, o que o CFL faz, se as partes voltam e a acurácia de cada variante (D-063). |
| [plano-dropout-stocfl.md](plano-dropout-stocfl.md) | Plano da implementação de dropout com retorno no StoCFL (branch `dropout-stocfl`): por que não basta variar `m`, o processo de disponibilidade, as mudanças no código, os testes e a documentação a atualizar. Traz as decisões tomadas (D-032). Implementados os passos 1 a 4 (módulo `availability.py`, testes, `StoCFL-FCC+CFL.py` e o notebook `projetos/StoCFL/teste-dropout.ipynb`) e a grade completa do notebook (120 execuções, 2026-11-09, D-037); faltam os outros dois scripts e o relatório das execuções. |
| [plano-dropout-treino-stocfl.md](plano-dropout-treino-stocfl.md) | Plano da simulação do dropout com retorno em ambiente de aprendizado federado (`--train 1`), continuação do teste só de clusterização: MNIST non-IID por Dirichlet nos rótulos (`α` = 0.5 e 1.0, sem rotação), `n = 240`, 10 seeds, `m` = 100% e 50%, sem dropout e com `d` = 0,05 e 0,1, 50 rodadas (120 execuções) e `τ` escolhido por uma varredura. O algoritmo não recebe o nº de clusters. Traz a calibração de tempo, como o D-PRIDE faz o non-IID, o que se mediu do efeito dele na clusterização do StoCFL, as mudanças de código, as métricas, os passos, a verificação e as pendências (D-043 e D-044). Passos 2 e 3 feitos (particionador Dirichlet, `--dirichlet_alpha` e recall por classe, D-045; `τ = 0.84683` escolhido por Monte Carlo, D-046) 4 e 5 (notebook `teste-dropout-treino.ipynb` e smoke test, D-047 e D-048); depois, o cache de lotes do trainer (D-049), a sensibilidade ao gabarito e o segundo `τ`, 0.8 (D-050, D-051); a grade de 240 execuções foi executada de 2026-11-10 a 12, com os resultados no guia, 4.11 (D-055). |
| [resultados/](resultados/README.md) | Resultados antigos das execuções do StoCFL em JSON compactado (desde a D-054 os novos ficam só em `logs/`, fora do git): a grade do teste de dropout, o teste de `m` e da busca de `τ` e o Monte Carlo sobre `τ` com rótulos Dirichlet, guardados depois que os logs foram apagados (D-040, D-041). |
| [decisoes.md](decisoes.md) | Registro das decisões tomadas sobre o repositório, com as alternativas consideradas e o motivo de cada escolha. |
| [maquinas.html](maquinas.html) | Fonte da página [Máquinas das simulações](https://claude.ai/artifact/VVMQLAijEnj9ekFLEXnvJJ): hardware, ambiente e desempenho de cada máquina, e a regra de determinismo entre máquinas (D-078). |
| [backlog.md](backlog.md) | Trabalho aprovado para mais tarde: recursos que os artigos descrevem e o código ainda não tem. |

## Por onde começar

1. Leia a seção 1 do [guia](guia.md) para ver a estrutura do repositório.
2. Para entender os algoritmos, leia as seções 3.1 (CFL) e 4.1 (StoCFL).
3. Antes de rodar ou modificar o código, leia os bugs conhecidos: seções 3.7 (CFL) e 4.12 (StoCFL).

Os caminhos no guia são relativos a `projetos/`.
