"""Avaliação de um modelo num conjunto de teste."""
import torch


def avaliar_por_classe(modelo, criterio, lotes_de_teste):
    """Mesma conta do `evaluate` do FedLab (perda somada sobre os lotes, acertos / total), mais o recall e a precisão por classe.

    Faz uma só passada pelo teste. Devolve `(perda, acuracia, recall, precisao)`, com `recall[c]` = acertos da classe `c`
    dividido pelas amostras de `c` (`None` se o teste não tem nenhuma amostra de `c`) e `precisao[c]` = acertos da classe
    `c` dividido pelas previsões `c` (`None` se o modelo não previu `c` nenhuma vez; D-121). Com o recall, a precisão e a
    distribuição de rótulos de um cliente ou cluster dá para calcular a acurácia, a precisão e o F1 ponderados por essa
    distribuição, que o teste global balanceado não mede (D-045, D-121).
    """
    modelo.eval()
    dispositivo = next(modelo.parameters()).device
    soma_das_perdas, acertos, total = 0.0, 0, 0
    acertos_por_classe, amostras_por_classe, previsoes_por_classe = None, None, None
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
            p = torch.bincount(previstos, minlength=num_classes).cpu()
            if acertos_por_classe is None:
                acertos_por_classe, amostras_por_classe, previsoes_por_classe = h, c, p
            else:
                acertos_por_classe, amostras_por_classe, previsoes_por_classe = (
                    acertos_por_classe + h, amostras_por_classe + c, previsoes_por_classe + p)
    acertos_por_classe = acertos_por_classe.tolist()
    recall = [h / c if c > 0 else None for h, c in zip(acertos_por_classe, amostras_por_classe.tolist())]
    precisao = [h / p if p > 0 else None for h, p in zip(acertos_por_classe, previsoes_por_classe.tolist())]
    return soma_das_perdas, acertos / total, recall, precisao
