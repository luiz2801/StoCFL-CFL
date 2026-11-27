# Diagrama de sequência: StoCFL, CFL e StoCFL + CFL tardio

Troca de mensagens entre o pipeline, o servidor, a divisão do CFL, o treinador, os dados e os logs durante `pipelines/executar_pipeline.py`. O servidor (`ServidorStoCFL`) comanda a rodada. O treinador (`TreinadorClientes`, um `SerialTrainer` do FedLab) representa todos os clientes e treina um de cada vez no mesmo processo. A `DivisaoCFL` é o objeto do servidor que decide e aplica as divisões. A flag `train` separa só o agrupamento (`train=0`) do treino em dois níveis (`train=1`), e o `--cenario` (`stocfl`, `cfl` ou `stocfl_cfl_tardio`) fixa as flags `split`, `stocfl`, `after_split` e `split_from`, na tabela de `diagrama-atividades-stocfl.md`.

## Diagrama

```mermaid
sequenceDiagram
    autonumber
    participant Main as Pipeline (executar_pipeline)
    participant S as Servidor (ServidorStoCFL)
    participant C as DivisaoCFL
    participant T as Treinador (clientes simulados)
    participant D as Dados (ParticionadorBase)
    participant L as Logs (Logger, .log e .pkl)

    Note over Main,L: Preparação
    Main->>Main: ler_argumentos (aplicar_cenario e validar) e fixar_sementes(seed)
    opt process == 1
        Main->>D: gerar_particoes(args), conforme dataset, label_groups, dirichlet_alpha e tam_min/tam_max
        D-->>Main: partições gravadas em disco (rotação, Dirichlet ou grupos de rótulos, e com tam_min, n_i amostras por cliente)
    end
    Main->>T: TreinadorClientes(modelo, args)
    T->>D: ParticionadorBase(root, save_dir)
    Note right of T: com memoria_kib, limite = imagens em uint8 que cabem no orçamento
    Main->>L: Logger("StoCFL", ...) e registrar os argumentos
    Main->>S: ServidorStoCFL(modelo, cuda, treinador, args)
    Note right of S: um cluster por cliente, psi vazio, modelo_global e ancora = modelo inicial
    S->>C: DivisaoCFL(servidor)
    Main->>S: executar()
    opt memoria_kib
        S->>T: tamanhos_dos_clientes()
        T->>D: carregar_conjunto(cid) de todos, só na primeira vez
        T-->>S: n_i de cada cliente
        S->>L: memoria.pkl e a linha "Memory" do log
    end

    Note over S,L: Rodadas de comunicação (com_round)
    loop a cada rodada
        alt drop maior que 0
            S->>S: disponibilidade.avancar(), quem cai e quem volta nesta rodada
            S->>L: "unavailable" e availability.pkl
            S->>S: sortear min(num_per_round, nº de disponíveis) clientes entre os disponíveis
        else drop igual a 0
            S->>S: sortear num_per_round clientes entre todos
        end
        S->>L: "Starting round" com os ids sorteados

        Note over S,T: Observação a partir da ancora
        S->>T: observar(nao_observados, ancora, rodada)
        loop para cada sorteado que ainda não tem psi
            alt sem memoria_kib, ou psi_dados inteiro
                T->>D: carregar_lotes(cid, obbs ou o limite), só na primeira vez
                D-->>T: DataLoader, cujos lotes o treinador guarda em memória (obter_lotes)
            else psi_dados amostra
                T->>T: amostrar_da_rodada(cid, rodada), a amostra com que ele treina nesta rodada
            end
            T->>T: calcular_psi, gradiente normalizado na ancora, sem treinar
        end
        T-->>S: representações normalizadas
        S->>S: psi[cid] = representação
        opt houve clientes novos
            S->>L: atualizar_cosseno_psi grava psi_cos.pkl
        end

        alt stocfl == 1
            Note over S,L: Agrupamento por união
            S->>S: centro_do_cluster, média dos psi de todos os membros de cada cluster sorteado
            opt mais de 1 cluster sorteado
                S->>S: matriz_de_cossenos (ou em bloco com gpu_server) e ordenar_pares (do maior ao menor)
                S->>L: cos_rec.log
                loop para cada par, do maior cosseno ao menor
                    alt cosseno acima de tau
                        S->>C: separadas e proibidas dos clientes dos dois clusters
                        C-->>S: remerge registrado (separadas) ou fusão bloqueada (cannot_link)
                        S->>S: unir(a, b)
                    else cosseno não passa de tau
                        Note over S: break, os pares restantes têm cosseno menor
                    end
                end
            end
        else stocfl == 0 (CFL isolado), rodada 0
            S->>S: unir todos os clientes num cluster só
        end
        S->>L: registrar_particao grava cluster_rec.log e cluster.pkl

        opt train == 1 e nenhum cliente sorteado
            S->>S: accuracy.pkl recebe uma entrada vazia, sem treino
            S->>L: accuracy.pkl
        end

        opt train == 1 e há clientes sorteados
            Note over S,T: Treino em dois níveis
            S->>S: clusters sem modelo recebem deepcopy(ancora)
            S->>T: treinar(clientes_da_rodada, modelos_dos_clusters, modelo_global, rodada)
            loop para cada cliente sorteado
                alt sem memoria_kib
                    T->>T: obter_lotes(cid, batch_size), lotes já em memória
                else memoria_kib
                    T->>T: amostrar_da_rodada(cid, rodada), min(n_i, limite) imagens sorteadas por (seed, rodada, cid)
                end
            end
            loop para cada cliente sorteado
                T->>T: _treinar_com_termo_proximal com os lotes dele, parte do modelo do cluster com termo proximal no modelo_global
            end
            loop para cada cliente sorteado
                T->>T: _treinar_sozinho com os mesmos lotes, parte do modelo_global da rodada
            end
            T-->>S: modelos_treinados, globais_treinados e amostras (m_i, as imagens de cada cliente)
            S->>S: atualizacoes[cid] = dW (modelo treinado do cliente − modelo do cluster dele)
            S->>S: modelo_global = FedAvg(globais_treinados), com pesos m_i se fedavg_ponderado, senão iguais

            loop para cada cluster sorteado
                S->>S: modelo_do_cluster[cluster] = FedAvg dos modelos treinados, com os mesmos pesos
                S->>T: obter_lotes_de_teste(grupo do primeiro cliente)
                opt primeiro uso deste teste
                    T->>D: carregar_lotes(grupo, 4096, "test")
                    D-->>T: DataLoader de teste, cujos lotes ficam em memória
                end
                T-->>S: lotes de teste (em memória)
                S->>S: avaliar_por_classe do modelo do cluster e do modelo_global (acurácia, recall e precisão por classe)
                S->>L: acurácia e perda do cluster
            end
            S->>L: Global acc e accuracy.pkl (com os recalls)
            S->>S: avaliar_clientes (reaproveita os testes da rodada)
            S->>L: accuracy_clients.pkl

            S->>C: normas_dos_clusters(atualizacoes)
            C-->>S: ‖média dW‖, max ‖dW_i‖ e menor cosseno de psi de cada cluster com 2+ membros
            S->>L: norms.pkl

            opt split == 1 e rodada a partir de split_from
                S->>C: passo_de_divisao(rodada, normas, atualizacoes)
                loop para cada cluster com 2+ membros
                    opt candidato (stocfl igual a 0, ou menor cosseno de psi no máximo tau) e critério do CFL (norma da média dos dW abaixo de eps1 e maior norma acima de eps2)
                        C->>C: matriz de cossenos dos dW e bipartir (Algoritmo 1 do CFL)
                        C->>L: "CFL split accepted" ou "rejected", com alpha_cross_max
                        opt gamma_max abaixo de √((1 − alpha_cross_max)/2)
                            C->>S: dividir: novos clusters, cópia do modelo do pai, separadas (e proibidas com cannot_link)
                        end
                    end
                end
                opt alguma divisão aceita
                    C->>S: registrar_particao
                    opt after_split == reanchor
                        C->>S: ancora = modelo_global treinado
                        C->>T: observar(todos os observados, ancora, rodada)
                        T-->>C: novos psi
                        C->>L: atualizar_cosseno_psi grava psi_cos.pkl
                    end
                end
                C-->>S: resumo (candidates, fired, accepted, rejected, reanchor)
            end
        end
        S->>L: timeline.pkl e split_events.pkl
    end
```

## Pontos de atenção

- **Disponibilidade só no servidor.** `disponibilidade.avancar()` é uma chamada local do servidor, sem troca de mensagem com o treinador: o cliente indisponível simplesmente não entra na lista passada a `observar` e `treinar`. Só roda com `drop > 0` e é incompatível com a divisão pelo CFL. Numa rodada sem nenhum cliente disponível, `observar` e `fundir_clusters` recebem listas vazias e não fazem nada, e o treino é pulado.
- **Dados non-IID sem mudar o treinador.** Só a preparação muda com `dirichlet_alpha`, `label_groups` ou `tam_min`/`tam_max`: `gerar_particoes` grava os arquivos no mesmo formato, e o treinador lê os dados como sempre.
- **Memória limitada só no treinador.** Com `memoria_kib`, quem decide o que o cliente vê na rodada é o treinador (`amostrar_da_rodada`): o servidor só passa a `rodada` a `observar` e `treinar` e recebe de volta o nº de imagens de cada cliente, o peso dele no FedAvg ponderado. A amostra depende só de `(seed, rodada, cliente)`, então não depende da ordem em que os clientes treinam, e é a mesma nos dois laços de treino.
- **Treinador único.** Os clientes não existem como objetos. O servidor chama o treinador com uma lista de ids, e o treinador carrega os dados de cada cliente do disco na primeira vez que precisa e os mantém em memória (`obter_lotes`). Num sistema distribuído, as setas `observar` e `treinar` seriam mensagens de rede.
- **`observar` é chamado sempre.** Quando todos os sorteados já têm `psi`, a lista `nao_observados` é vazia e nenhum cliente calcula o gradiente. Por isso o laço de observação fica vazio nas rodadas em que não aparece nenhum cliente novo.
- **Cosseno entre clusters, não entre clientes.** A matriz usa o centro de cada cluster sorteado, a média dos `psi` de todos os seus membros. Só clusters sorteados na rodada são comparados.
- **A `DivisaoCFL` age sobre o servidor.** Ela não tem estado dos clusters: lê e altera `membros_do_cluster`, `cluster_do_cliente`, `modelo_do_cluster`, `ancora` e `psi` do servidor, e guarda só o que é dela (`separadas`, `proibidas` e `eventos`). A fusão do StoCFL consulta `separadas` e `proibidas`; por isso o diagrama mostra a seta do servidor para ela.
- **Disco só na primeira vez.** O `TreinadorClientes` lê o arquivo de cada cliente e de cada teste uma vez por execução e guarda os lotes (`obter_lotes`) e, com `memoria_kib`, o conjunto (`obter_conjunto`), de que sai a amostra de cada rodada. Com batch cheio e `obbs` omitido, a observação e o treino usam o mesmo lote. Os resultados não mudam: os arquivos não mudam durante a execução e o `DataLoader` não embaralha.
- **Dois laços de treino separados.** No `treinar`, os lotes de cada cliente são escolhidos uma vez, e todos os clientes treinam primeiro o modelo do cluster, e só depois o modelo global, com esses lotes. Nos dois laços, cada cliente parte do modelo enviado pelo servidor naquela rodada.
- **O passo do CFL vem depois do treino e da avaliação.** O `cluster.pkl` é gravado antes da divisão, então a partição dele tem os clusters de depois da fusão e de antes da divisão; a partição final da rodada está em `timeline.pkl` (`clusters_end`).
- **Arquivos reescritos.** `cos_rec.log` e `cluster_rec.log` são apagados e recriados a cada rodada, então o disco guarda só o estado da última. O histórico completo dos clusters fica em `cluster.pkl`.
