# projetos

Os subprojetos do repositório. Cada um tem a sua própria pasta, e o README de cada um descreve como instalar e executar. Eles não têm repositório git próprio: o git é o da raiz. A coluna "Origem" mostra a autoria original; os detalhes e as licenças estão nos [créditos](../README.md#créditos).

| Subprojeto | Tema | Linguagem e stack | Origem |
|---|---|---|---|
| [clustered-federated-learning](clustered-federated-learning/) | CFL: clusterização divisiva de clientes em FL | Python, PyTorch, Jupyter | Felix Sattler et al. |
| [clusterizacao-fl](clusterizacao-fl/) | StoCFL (clusterização estocástica e aglomerativa de clientes, com participação parcial), CFL isolado e StoCFL + CFL tardio, num pacote só com um pipeline | Python, PyTorch, FedLab 1.2.1 | Dun Zeng et al. (código original) |
| [StoCFL](StoCFL/) | Logs e notebooks dos estudos (sem código desde a D-103; os dados ficam em `datasets/`, na raiz, desde a D-116) | Jupyter, Plotly | — |

## Diagramas

O CFL e o StoCFL têm três diagramas Mermaid cada, em dois níveis de detalhe:

| Para quem | Diagrama | O que mostra |
|---|---|---|
| Quem não conhece o código | **Simples** ([CFL](clustered-federated-learning/diagrama-simples-cfl.md), [StoCFL](clusterizacao-fl/diagrama-simples-stocfl.md)) | Só os passos do processo, em linguagem comum, com um glossário. Sem funções nem argumentos. |
| Quem vai ler ou alterar o código | **Técnico**: atividades ([CFL](clustered-federated-learning/diagrama-atividades-cfl.md), [StoCFL](clusterizacao-fl/diagrama-atividades-stocfl.md)) e sequência ([CFL](clustered-federated-learning/diagrama-sequencia-cfl.md), [StoCFL](clusterizacao-fl/diagrama-sequencia-stocfl.md)) | As funções chamadas, os argumentos e as flags, os valores usados e as mensagens trocadas entre as partes. |

## Relação entre os projetos

- `clustered-federated-learning` e `clusterizacao-fl` implementam os algoritmos de aprendizado federado com clusterização: o primeiro, o CFL original em notebook; o segundo, o StoCFL, o CFL e a combinação dos dois num pipeline. `StoCFL/` guarda os logs e os notebooks dos estudos, e os dados ficam em `datasets/`, na raiz do repositório. O guia em [../docs/guia.md](../docs/guia.md) compara os dois (seção 5).
