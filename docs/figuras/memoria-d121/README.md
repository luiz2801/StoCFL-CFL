# Figuras do notebook memoria-d121

Os gráficos do notebook [clusterizacao/memoria-d121.ipynb](../../../projetos/algoritmos/notebooks/clusterizacao/memoria-d121.ipynb), exportados pela célula de exportação do próprio notebook (D-139 e D-141). São 64 figuras, cada uma com dois arquivos de mesmo nome:

- **`.svg`**: vetorial, com o valor em cima de cada ponto e de cada barra, na cor da série. O histograma mostra a contagem de clientes em cada coluna.
- **`.csv`**: os números que a figura mostra, uma linha por ponto, com as colunas `painel` (o título do painel), `eixo_y` (o título do eixo y da linha, quando há), `serie` (a legenda, quando há), `tracejado` (`sim` nas séries tracejadas), `x`, `valor` (a média das 4 seeds) e `desvio` (o desvio entre as 4 seeds). Vírgula como separador, ponto decimal, UTF-8. O modo do `Ψ` e o cenário não estão no CSV: estão no caminho da figura.

## Organização

Cada figura mostra **um** dataset, uma partição, um cenário e um modo do `Ψ`. O caminho é `<dataset>/<partição>/<cenário>/<Ψ>/`:

- `<dataset>`: `mnist`, `cifar10` ou `cifar100`.
- `<partição>`: `grupos` (grupos de classes) ou `dirichlet`.
- `<cenário>`: nos grupos, `k4` ou `k20` (o `k` do CIFAR-100 tem duas montagens); no Dirichlet, `alpha-0.5` ou `alpha-1.0`.
- `<Ψ>`: `inteiro` ou `amostra`. A pasta `comparacao/` tem as figuras que mostram os dois modos juntos.

```
mnist/
  grupos/tamanho-clientes
  grupos/comparacao/psi-amostra-x-inteiro-ari     dispersão, juntando os cenários do MNIST
  grupos/k4/inteiro/ e amostra/                   metricas-por-q, metricas-rodada-a-rodada
  grupos/k4/inteiro/                              condicoes-por-q, acuracia-rodada-a-rodada-condicoes
  grupos/k4/comparacao/medida-v                   medida V por q, com os dois modos
  dirichlet/tamanho-clientes
  dirichlet/comparacao/psi-amostra-x-inteiro-ari  dispersão, juntando os α do MNIST
  dirichlet/alpha-0.5/inteiro/ e amostra/         metricas-rodada-a-rodada
  dirichlet/alpha-0.5/comparacao/                 metricas-rodada50 (9 painéis, com os dois modos)
  dirichlet/alpha-0.5/inteiro/                    condicoes-dcl-dsl
  dirichlet/alpha-1.0/...                         o mesmo
cifar10/   (como mnist, com só k4)
cifar100/  (como mnist, com k4 e k20)
```

## O que cada figura mostra

| Arquivo | O que mostra |
|---|---|
| `tamanho-clientes` | Histograma do tamanho dos clientes, com a linha do limite de memória |
| `metricas-por-q` | As 9 métricas contra o gabarito na rodada 50, por `q` (uma série: o modo do `Ψ` da pasta) |
| `metricas-rodada-a-rodada` (grupos) | ARI, acurácia ponderada e do modelo global, rodada a rodada, uma curva por `q` |
| `metricas-rodada-a-rodada` (Dirichlet) | As 8 métricas rodada a rodada, com a faixa de desvio (uma série: o modo do `Ψ` da pasta) |
| `psi-amostra-x-inteiro-ari` | ARI com `Ψ` amostra × `Ψ` inteiro; cada ponto é um cenário e um `q` (ou um `α`) |
| `medida-v` | Medida V por `q`, com `Ψ` inteiro e `Ψ` amostra |
| `metricas-rodada50` | As 8 métricas e a medida V na rodada 50, com as barras dos dois modos |
| `condicoes-por-q` | As 4 condições do benchmark (`bsl`, `dcl`, `dsl`, `bcl`) por `q`, na rodada 50 (D-129); × marca divergência |
| `acuracia-rodada-a-rodada-condicoes` | Acurácia ponderada e do modelo global por rodada, para `q` = 0,5 e 0,9, com as 4 condições |
| `condicoes-dcl-dsl` | `dcl` × `dsl` no Dirichlet, na rodada 50 |

As condições do benchmark só foram simuladas com o `Ψ` inteiro, por isso só estão na pasta `inteiro/`.

## Ressalvas

- **Rótulos:** em cada figura, cada ponto tem o seu valor. Nas curvas rodada a rodada, cada linha tem 50 rótulos, e eles podem se sobrepor. Nessas figuras, o CSV tem os mesmos números.
- **Dirichlet:** o gabarito é o agrupamento de Ward, que é fraco, e o nº de clusters não tem valor certo (D-046 e o [dicionário das métricas](../../estudos/dicionario-metricas-d121.md)).

## Como regerar

Rodar o notebook inteiro (`memoria-d121.ipynb`) regrava as 64 figuras. Se um cenário ou um nome mudar, o arquivo antigo fica para trás e precisa ser apagado à mão. A geração depende do kaleido e do Chrome do `.venv` (ver [README da raiz](../../../README.md)).
