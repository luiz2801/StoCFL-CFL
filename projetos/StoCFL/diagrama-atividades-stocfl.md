# Diagrama de atividades: StoCFL, CFL e StoCFL + CFL tardio

Fluxo de uma execução de `pipelines/executar_pipeline.py`, com o `ServidorStoCFL` ([servidor.py](stocfl/servidor.py)), a `DivisaoCFL` ([divisao_cfl.py](stocfl/divisao_cfl.py)) e o `TreinadorClientes` ([treino.py](stocfl/treino.py)). Os três cenários (`--cenario`) usam o mesmo laço; só mudam quatro flags (`--split`, `--stocfl`, `--after_split`, `--split_from`), na tabela do fim. A flag `train` separa dois procedimentos:

- `train=0`: só o agrupamento estocástico de clientes (FCC); o passo do CFL não roda, porque precisa das atualizações do treino.
- `train=1`: agrupamento mais o treino federado em dois níveis e, conforme o cenário, a divisão pelo CFL.

No StoCFL, cada cliente começa sozinho e os clusters só são unidos. No CFL (`--stocfl 0`), todos começam num cluster único e só são divididos, como no notebook do CFL original. No tardio, o StoCFL une sozinho até a rodada R e, depois, o CFL pode dividir.

## Diagrama

```mermaid
flowchart TD
    classDef sc fill:#eef2f7,stroke:#5b7083,color:#16232a
    classDef cl fill:#fff1d6,stroke:#b9770e,color:#16232a
    classDef sv fill:#e1effd,stroke:#2e6fb7,color:#16232a
    classDef mg fill:#d6efeb,stroke:#09766e,stroke-width:2px,color:#16232a
    classDef dv fill:#f9dede,stroke:#b03a3a,stroke-width:2px,color:#16232a
    classDef ctl fill:#ffffff,stroke:#5b7083,color:#16232a
    classDef node0 fill:#16232a,stroke:#16232a,color:#ffffff

    Ini(("Início")):::node0

    %% ---------- Preparação ----------
    P1["ler_argumentos: ler a linha de comando, aplicar_cenario (preenche split, stocfl,<br/>after_split e split_from) e validar; fixar_sementes(seed)"]:::sc
    D0{"process == 1?"}:::ctl
    P3["gerar_particoes: gravar n partições em save_dir<br/>rotação (MNIST: k ângulos 360°·i/k · CIFAR-10: 0° e 180°), Dirichlet nos rótulos (k = 1)<br/>ou grupos de rótulos (label_groups, com mix); CIFAR-100: Dirichlet ou superclasses<br/>com tam_min e tam_max: cada cliente fica com n_i ~ U{tam_min..tam_max} amostras da sua fatia"]:::sc
    P4["Escolher modelo e treinador<br/>mnist: MLPMnist · cifar: CNNCifar10 · cifar100: CNNCifar100<br/>TreinadorClientes (ou TreinadorClientesNaGPU com gpu_server)<br/>com memoria_kib: limite = imagens em uint8 que cabem em memoria_kib · fracao_memoria"]:::sc
    P5["Criar a pasta de logs (nome_da_pasta_de_logs) e o Logger, registrar os argumentos"]:::sc
    P6["ServidorStoCFL: cada cliente em seu próprio cluster<br/>psi = {}, modelo_do_cluster = {}<br/>modelo_global = ancora = modelo inicial<br/>disponibilidade = Disponibilidade(n, drop, drop_rounds, seed) · DivisaoCFL(servidor)<br/>pesos do FedAvg: m_i com fedavg_ponderado, senão iguais · com memoria_kib: memoria.pkl"]:::sv

    %% ---------- Rodada ----------
    Ddrop{"drop #gt; 0?"}:::ctl
    AV1["disponibilidade.avancar(): atualizar quem cai e quem volta<br/>gravar os indisponíveis no log (unavailable) e em availability.pkl"]:::sv
    S1A["Sortear min(num_per_round, nº de disponíveis) clientes<br/>só entre os disponíveis (ordenados; nenhum disponível: lista vazia)"]:::sv
    S1["Sortear num_per_round clientes entre todos (ordenados)"]:::sv

    subgraph RO["para cada sorteado que ainda não tem psi"]
        OB1["calcular_psi: gradiente da perda na ancora, sem treinar, e normalizado<br/>em todo o dataset (com memoria_kib, em lotes que cabem no limite)<br/>ou, com psi_dados amostra, só na amostra da rodada"]:::cl
        OB2["psi[cid] = gradiente normalizado<br/>(calculado uma única vez por cliente, salvo reancoragem)"]:::sv
    end
    PC["atualizar_cosseno_psi: cossenos entre os psi observados, em psi_cos.pkl<br/>(só se houve clientes novos)"]:::sv

    Dsto{"stocfl == 1?"}:::ctl
    K1["clusters_sorteados = clusters atuais dos clientes sorteados<br/>centro_do_cluster = média dos psi de todos os membros (Eq. 2)"]:::sv
    Dk{"mais de 1 cluster sorteado?"}:::ctl
    K3["matriz_de_cossenos (ou _em_bloco com gpu_server) entre os centros<br/>ordenar_pares: do maior cosseno ao menor"]:::sv

    subgraph RP["para cada par de clusters, em ordem decrescente de cosseno"]
        Dtau{"cosseno #gt; tau?"}:::mg
        U1["unir(a, b): juntar os clientes no cluster de menor id<br/>e esvaziar o outro; o modelo do cluster maior prevalece"]:::mg
        BRK["break: os pares restantes têm cosseno ainda menor"]:::sv
    end
    UTD["rodada 0: unir todos os clientes num cluster só<br/>(nas outras rodadas, nenhuma fusão)"]:::mg

    K4["registrar_particao: gravar os clusters no log<br/>e checar que todos os clientes têm cluster; cluster.pkl"]:::sv
    Dtrain{"train == 1?"}:::ctl

    %% ---------- Treino em dois níveis ----------
    Dvaz{"há participantes na rodada?"}:::ctl
    TV["rodada vazia: accuracy.pkl recebe uma entrada com as listas vazias<br/>sem treino e sem avaliação, modelo_global não muda"]:::sv
    T1["clusters sorteados sem modelo recebem uma cópia da ancora (ω₀)"]:::sv
    Dmem{"memoria_kib?"}:::ctl
    AM["amostrar_da_rodada: cada cliente sorteado carrega uma amostra<br/>de min(n_i, limite) imagens, sortear_amostra(seed, rodada, cid)<br/>a mesma amostra serve aos dois treinos"]:::cl

    subgraph RL1["para cada cliente sorteado (modelo do cluster)"]
        L1["_treinar_com_termo_proximal: parte do modelo do cluster<br/>SGD com termo proximal ½·mu·‖w − w_global‖²"]:::cl
    end

    subgraph RL2["para cada cliente sorteado (modelo global)"]
        L2["_treinar_sozinho: SGD a partir do modelo_global<br/>todos partem do mesmo modelo_global da rodada"]:::cl
    end

    T3["atualizacoes[cid] = dW (modelo treinado do cliente − modelo do cluster dele)<br/>modelo_global = FedAvg dos modelos globais treinados<br/>(ponderado por m_i, as imagens de cada cliente na rodada, com fedavg_ponderado)"]:::sv

    subgraph RC["para cada cluster sorteado"]
        A1["modelo_do_cluster[cluster] = FedAvg dos modelos<br/>treinados dos seus clientes sorteados (com os mesmos pesos)"]:::sv
        A2["avaliar_por_classe do modelo do cluster no teste do grupo<br/>do primeiro cliente do cluster (acurácia, recall e precisão por classe)"]:::sv
        A3["avaliar_por_classe do modelo_global no mesmo teste<br/>(uma avaliação por grupo, reaproveitada)"]:::sv
    end

    T5["Registrar as acurácias no log e em accuracy.pkl (com os recalls)<br/>avaliar_clientes: acurácia do cluster de cada cliente (accuracy_clients.pkl)"]:::sv
    T6["normas_dos_clusters: ‖média dW‖, max ‖dW_i‖ e o menor cosseno de psi<br/>de cada cluster com 2+ membros (norms.pkl, desde a rodada 0)"]:::dv
    Dcfl{"split == 1 e<br/>rodada #gt;= split_from?"}:::ctl

    %% ---------- Passo do CFL ----------
    subgraph RD["para cada cluster com 2+ membros"]
        Dcand{"candidato? stocfl == 0, ou<br/>menor cosseno de psi #lt;= tau"}:::dv
        Dcrit{"critério do CFL: ‖média dW‖ #lt; eps1<br/>e max ‖dW_i‖ #gt; eps2?"}:::dv
        BP["bipartir: Algoritmo 1 do CFL sobre o cosseno dos dW<br/>alpha_cross_max = maior cosseno entre os dois lados"]:::dv
        Dgam{"gamma_max #lt; √((1 − alpha_cross_max)/2)?"}:::dv
        DV["dividir: o lado com o cliente c fica com o id c, o outro com o menor id dos seus clientes<br/>os dois lados começam com uma cópia do modelo do pai<br/>(cannot_link: pares proibidos de se fundir de novo)"]:::dv
    end
    Daft{"alguma divisão aceita<br/>e after_split == reanchor?"}:::ctl
    RA["reancorar: ancora = modelo_global treinado<br/>psi de todos os clientes observados recalculado (psi_cos.pkl)<br/>com psi_dados amostra, na amostra desta rodada"]:::dv

    TL["linha do tempo da rodada: o que o StoCFL e o CFL fizeram (timeline.pkl, split_events.pkl)"]:::sv
    Dend{"há mais rodadas?"}:::ctl
    Fim((("Fim"))):::node0

    Ini --> P1 --> D0
    D0 -->|"sim"| P3 --> P4
    D0 -->|"não"| P4
    P4 --> P5 --> P6 --> Ddrop
    Ddrop -->|"sim"| AV1 --> S1A
    Ddrop -->|"não"| S1
    S1A --> OB1
    S1 --> OB1
    OB1 --> OB2 --> PC --> Dsto
    Dsto -->|"sim"| K1 --> Dk
    Dsto -->|"não (CFL isolado)"| UTD --> K4
    Dk -->|"sim"| K3 --> Dtau
    Dk -->|"não"| K4
    Dtau -->|"sim"| U1 --> K4
    Dtau -->|"não"| BRK --> K4
    K4 --> Dtrain
    Dtrain -->|"sim"| Dvaz
    Dvaz -->|"não"| TV --> TL
    Dvaz -->|"sim"| T1 --> Dmem
    Dmem -->|"sim"| AM --> L1
    Dmem -->|"não"| L1
    L1 --> L2 --> T3 --> A1 --> A2 --> A3 --> T5 --> T6 --> Dcfl
    Dcfl -->|"sim"| Dcand
    Dcfl -->|"não"| TL
    Dcand -->|"não"| Dcand
    Dcand -->|"sim"| Dcrit
    Dcrit -->|"não"| Daft
    Dcrit -->|"sim"| BP --> Dgam
    Dgam -->|"rejeitada"| Daft
    Dgam -->|"aceita"| DV --> Daft
    Daft -->|"sim"| RA --> TL
    Daft -->|"não"| TL
    Dtrain -->|"não"| TL
    TL --> Dend
    Dend -->|"sim, próxima rodada"| Ddrop
    Dend -->|"não"| Fim

    style RO fill:none,stroke:#586a71,stroke-dasharray:6 4
    style RP fill:none,stroke:#586a71,stroke-dasharray:6 4
    style RL1 fill:none,stroke:#586a71,stroke-dasharray:6 4
    style RL2 fill:none,stroke:#586a71,stroke-dasharray:6 4
    style RC fill:none,stroke:#586a71,stroke-dasharray:6 4
    style RD fill:none,stroke:#586a71,stroke-dasharray:6 4
```

### Legenda

```mermaid
flowchart LR
    classDef sc fill:#eef2f7,stroke:#5b7083,color:#16232a
    classDef cl fill:#fff1d6,stroke:#b9770e,color:#16232a
    classDef sv fill:#e1effd,stroke:#2e6fb7,color:#16232a
    classDef mg fill:#d6efeb,stroke:#09766e,stroke-width:2px,color:#16232a
    classDef dv fill:#f9dede,stroke:#b03a3a,stroke-width:2px,color:#16232a

    L1["Pipeline (pipeline.py, argumentos.py)"]:::sc
    L2["Servidor (ServidorStoCFL)"]:::sv
    L3["Treinador (clientes simulados em série)"]:::cl
    L4["Trajeto em que dois clusters são unidos"]:::mg
    L5["Passo do CFL (DivisaoCFL): critério e divisão"]:::dv
```

Os retângulos tracejados são repetições (UML: região de expansão). Losangos são decisões. A cor indica quem executa a atividade, no lugar das raias, porque o Mermaid não desenha raias de verdade. No passo do CFL, o laço de clusters é uma sequência de decisões por cluster: o "não" do candidato (e o "não" do critério) passa direto para o próximo cluster, e, depois do último, para a decisão da reancoragem.

## Como o fluxo funciona

- **Disponibilidade opcional.** Com `drop > 0`, a cada rodada `disponibilidade.avancar()` decide quem está indisponível: um cliente disponível cai com probabilidade `drop` e fica fora de 1 a `drop_rounds` rodadas, e a rodada seguinte à ausência é de retorno (disponível, sem sorteio). Os `num_per_round` clientes são sorteados só entre os disponíveis, e, se houver menos disponíveis, participam todos. Com `drop = 0`, o sorteio é entre todos, e `disponibilidade` não é usada. O cliente que volta usa o `psi` já guardado e recebe os modelos atuais; o que está fora continua no seu cluster. A divisão pelo CFL não aceita `drop`.
- **Rodada vazia.** Se nenhum cliente estiver disponível, a lista da rodada é vazia: a observação e as uniões não fazem nada, `registrar_particao` ainda grava a partição, e o treino é pulado (com `train = 1`, `accuracy.pkl` recebe uma entrada vazia, para ter uma por rodada).
- **Agrupamento por união (StoCFL).** Todo cliente começa num cluster próprio (`membros_do_cluster[i] = [i]`). `unir` junta clusters, e só `DivisaoCFL.dividir` os separa, então sem divisão uma união errada não é desfeita.
- **CFL isolado (`stocfl = 0`).** Na rodada 0, `unir` põe todos os clientes num cluster só e `fundir_clusters` não roda mais. Todo cluster com 2+ membros é candidato (o `psi_min` e o `tau` não entram), e a divisão, o treino e a avaliação são os mesmos.
- **Dados em memória.** O `TreinadorClientes` lê o arquivo de cada cliente e de cada teste do disco só na primeira vez e guarda os lotes (`obter_lotes`); a observação, os dois treinos e a avaliação usam esses lotes. Isso não muda nenhum resultado, só o tempo.
- **Memória limitada opcional (D-118, D-120).** Com `memoria_kib`, a memória para as imagens de treino é o único gargalo do cliente: em cada rodada, cada cliente sorteado carrega uma única amostra de `min(n_i, limite)` imagens (`amostrar_da_rodada`), sorteada por `(seed, rodada, cliente)` e em ordem crescente, e treina com ela o modelo do cluster e o global. O `psi` sai do dataset inteiro, em lotes que cabem no limite (`psi_dados inteiro`), ou só da amostra da rodada (`psi_dados amostra`). Um cliente que cabe inteiro treina como sem o limite. Com `fedavg_ponderado` (o padrão com `memoria_kib`), os dois FedAvg ponderam pelo nº de imagens de cada cliente na rodada.
- **Representação calculada uma vez.** `psi[cid]` é calculado na primeira vez que o cliente é sorteado, como o gradiente normalizado da perda na `ancora`, sem treinar. Só a reancoragem do CFL o recalcula, para todos. O centro de um cluster é a média dos `psi` de todos os seus membros, e um cluster sorteado nunca tem membro sem `psi`.
- **Uniões em ordem de cosseno.** A matriz de cossenos é calculada uma vez por rodada. Os pares são percorridos do maior cosseno ao menor, e o primeiro par que não passa de `tau` encerra a rodada de uniões. Com `--stocfl 1 --split 1`, uma fusão que junta clientes separados por uma divisão é registrada como `remerge` (e, com `cannot_link`, é pulada).
- **Dois modelos por cliente.** No treino, cada cliente sorteado atualiza o modelo do seu cluster, com um termo proximal que o mantém perto de `modelo_global`, e treina também o modelo global. O servidor faz a média de cada um (FedAvg), com pesos iguais ou, com `fedavg_ponderado`, pelo nº de imagens com que cada cliente treinou.
- **Sinal do CFL.** A atualização `dW` de cada cliente sobre o modelo do cluster dele é guardada na rodada e alimenta o critério de norma e a bipartição. As normas são gravadas em toda rodada com treino, desde a rodada 0, mesmo antes de `split_from`.
- **Rótulos non-IID opcionais.** Com `dirichlet_alpha`, `gerar_particoes` substitui a rotação: cada classe é dividida entre os clientes com proporções `Dir(alpha)`, e há um só teste (`k = 1`). Com `label_groups`, os clientes ficam em grupos de classes, com gabarito. Com `tam_min` e `tam_max`, cada cliente fica só com `n_i` amostras da sua fatia. O resto do fluxo não muda.
- **Teste do cluster.** O teste usa o grupo do primeiro cliente do cluster (`int(membros[0] * k / n)`). Se um cluster misturar grupos, a acurácia dele só reflete um deles; `avaliar_clientes` testa o cluster em cada grupo que ele contém. Além da acurácia, `avaliar_por_classe` devolve o recall e a precisão de cada classe, gravados em `accuracy.pkl` e em `accuracy_clients.pkl`.
- **Avaliação sem repetição.** Cada modelo é testado uma vez por conjunto de teste na rodada, e `avaliar_clientes` reaproveita esses testes (D-074).

## Os três cenários

| Cenário | `split` | `stocfl` | `after_split` | `split_from` | O que acontece no laço |
| --- | --- | --- | --- | --- | --- |
| `stocfl` | 0 | 1 | `none` | 0 | Observação, fusão e treino. O passo do CFL não roda; as normas e os cossenos dos `psi` são gravados do mesmo jeito. |
| `cfl` | 1 | 0 | `none` | 0 | Na rodada 0, um cluster com todos. Sem fusão. A partir da rodada 0, o passo do CFL divide pelo critério de norma. |
| `stocfl_cfl_tardio` | 1 | 1 | `reanchor` | 20 | O StoCFL une sozinho até a rodada R − 1. A partir da rodada R, o passo do CFL pode dividir os clusters com algum par de `psi` de cosseno ≤ `tau`, e a reancoragem recalcula o `psi` de todos. |

Os dados e os modelos são os mesmos nos três: MNIST rotacionado (`MLPMnist`, `k = 4` por padrão, ou o `--k`), MNIST, CIFAR-10 ou CIFAR-100 com rótulos Dirichlet (`--dirichlet_alpha`, `k = 1`), MNIST, CIFAR-10 e CIFAR-100 em grupos de rótulos (`--label_groups`), ou CIFAR-10 rotacionado (`CNNCifar10`, `k = 2`). `--gpu_server 1` troca o treinador por `TreinadorClientesNaGPU` (os modelos e os `psi` ficam na GPU, e o servidor agrega e calcula os cossenos lá; o fluxo não muda). A divisão exige todos os clientes em toda rodada (`num_per_round = n`, sem `drop`) e `--eps1` e `--eps2`.
