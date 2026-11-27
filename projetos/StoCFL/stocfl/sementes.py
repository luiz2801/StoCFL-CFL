"""Sementes dos geradores aleatórios."""
import random

import numpy as np
import torch


def fixar_sementes(seed):
    """Fixa a semente do torch (CPU e todas as GPUs), do numpy e do `random`, e pede ao cuDNN algoritmos determinísticos.

    Sem o `cudnn.deterministic`, o treino das redes convolucionais (CIFAR-10 e CIFAR-100) muda de uma execução para outra.
    """
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    np.random.seed(seed)
    random.seed(seed)
    torch.backends.cudnn.deterministic = True
