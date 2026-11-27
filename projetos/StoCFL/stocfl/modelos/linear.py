import torch
import torch.nn.functional as F


class MLPMnist(torch.nn.Module):
    """MLP 784 -> 2048 -> 10 com `log_softmax` na saída (a entropia cruzada sobre o `log_softmax` dá o mesmo resultado)."""

    def __init__(self, h1=2048):
        super().__init__()
        self.fc1 = torch.nn.Linear(28 * 28, h1)
        self.fc2 = torch.nn.Linear(h1, 10)

    def forward(self, x):
        x = x.view(-1, 28 * 28)
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return F.log_softmax(x, dim=1)
