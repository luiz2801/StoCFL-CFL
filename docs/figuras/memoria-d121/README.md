# Figuras do notebook memoria-d121

Os 14 gráficos do notebook [clusterizacao/memoria-d121.ipynb](../../../projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb), exportados pela célula de exportação do próprio notebook (D-139). Cada gráfico tem dois arquivos com o mesmo nome:

- **`.svg`**: vetorial, com o valor em cima de cada ponto e de cada barra, na cor da série (o histograma mostra a contagem de clientes em cada coluna). Escala sem perda no artigo ou no zoom.
- **`.csv`**: os números que o gráfico mostra, uma linha por ponto, com as colunas `painel` (o título do painel), `eixo_y` (o título do eixo y da linha, quando há), `serie`, `tracejado` (`sim` nas séries tracejadas, que são o `Ψ` amostra), `x`, `valor` (a média das 4 seeds, como no gráfico) e `desvio` (o desvio entre as 4 seeds). Vírgula como separador, ponto decimal, UTF-8.

## Organização: `dataset/particoes`

```
mnist/dirichlet/         Dirichlet do MNIST
cifar10/dirichlet/       Dirichlet do CIFAR-10
cifar100/dirichlet/      Dirichlet do CIFAR-100
varios/grupos/           grupos de classes, com os datasets juntos
varios/dirichlet/        Dirichlet, com os datasets juntos
varios/ambas/            as duas partições (grupos e Dirichlet) numa mesma figura
```

As figuras de um dataset só ficam na pasta do dataset. As que comparam datasets ficam em `varios/`, separadas pela partição.

## Os arquivos

| Arquivo | O que mostra |
|---|---|
| `varios/ambas/tamanho-clientes` | Histograma do tamanho dos clientes contra o limite de memória, nos grupos e no Dirichlet |
| `varios/grupos/metricas-por-q-rodada50` | As métricas contra o gabarito na rodada 50, por `q` |
| `varios/ambas/psi-amostra-x-inteiro-ari` | ARI com `Ψ` amostra × `Ψ` inteiro, por configuração |
| `varios/dirichlet/metricas-rodada50` | As métricas do Dirichlet na rodada 50, por dataset e `α` |
| `varios/grupos/metricas-rodada-a-rodada` | ARI, acurácia ponderada e do modelo global, rodada a rodada, nos grupos |
| `varios/dirichlet/metricas-rodada-a-rodada` | O mesmo, no Dirichlet |
| `mnist/dirichlet/metricas-rodada-a-rodada` | As métricas do Dirichlet rodada a rodada, MNIST |
| `cifar10/dirichlet/metricas-rodada-a-rodada` | O mesmo, CIFAR-10 |
| `cifar100/dirichlet/metricas-rodada-a-rodada` | O mesmo, CIFAR-100 |
| `varios/ambas/medida-v-rodada50` | Medida V de `Ψ` inteiro × amostra, na rodada 50 |
| `varios/grupos/condicoes-por-q-rodada50` | As 4 condições (`bsl`, `dcl`, `dsl`, `bcl`) por `q`, na rodada 50 (D-129) |
| `varios/dirichlet/condicoes-dcl-dsl-rodada50` | `dcl` × `dsl` no Dirichlet, na rodada 50 |
| `varios/grupos/acuracia-ponderada-rodada-a-rodada` | Acurácia ponderada por rodada, nos grupos, com as 4 condições |
| `varios/grupos/acuracia-global-rodada-a-rodada` | Acurácia do modelo global por rodada, nos grupos, com as 4 condições |

## Ressalvas

- **Curvas rodada a rodada:** cada linha tem 50 rótulos, um por rodada, e eles se sobrepõem. Nessas figuras (`metricas-rodada-a-rodada` e as duas `acuracia-*`), leia os valores no CSV.
- **Dirichlet:** o gabarito é o agrupamento de Ward, que é fraco, e o nº de clusters não tem valor certo (D-046 e [dicionário das métricas](../../estudos/dicionario-metricas-d121.md)).

## Como regerar

Rodar o notebook inteiro (`memoria-d121.ipynb`) regrava os 28 arquivos. Se um nome mudar no notebook, o arquivo antigo fica para trás e precisa ser apagado à mão. A geração depende do kaleido e do Chrome do `.venv` (ver [README da raiz](../../../README.md)).
