"""Avaliação de um modelo num conjunto de teste."""
import torch


def avaliar_com_recall(modelo, criterio, lotes_de_teste):
    """Mesma conta do `evaluate` do FedLab (perda somada sobre os lotes, acertos / total), mais o recall por classe.

    Faz uma só passada pelo teste. Devolve `(perda, acuracia, recall)`, com `recall[c]` = acertos da classe `c` dividido
    pelas amostras de `c` (`None` se o teste não tem nenhuma amostra de `c`). Com o recall e a distribuição de rótulos de
    um cluster dá para calcular a acurácia ponderada por essa distribuição, que o teste global balanceado não mede (D-045).
    """
    modelo.eval()
    dispositivo = next(modelo.parameters()).device
    soma_das_perdas, acertos, total = 0.0, 0, 0
    acertos_por_classe, amostras_por_classe = None, None
    with torch.no_grad():
        for entradas, rotulos in lotes_de_teste:
            entradas = entradas.to(dispositivo)
            rotulos = rotulos.to(dispositivo)
            saidas = modelo(entradas)
            perda = criterio(saidas, rotulos)
            _, previstos = torch.max(saidas, 1)
            soma_das_perdas += perda.item()
            acertos += torch.sum(previstos.eq(rotulos)).item()
            total += len(rotulos)
            num_classes = saidas.shape[1]
            h = torch.bincount(rotulos[previstos.eq(rotulos)], minlength=num_classes).cpu()
            c = torch.bincount(rotulos, minlength=num_classes).cpu()
            acertos_por_classe, amostras_por_classe = (h, c) if acertos_por_classe is None else (acertos_por_classe + h, amostras_por_classe + c)
    recall = [h / c if c > 0 else None for h, c in zip(acertos_por_classe.tolist(), amostras_por_classe.tolist())]
    return soma_das_perdas, acertos / total, recall
