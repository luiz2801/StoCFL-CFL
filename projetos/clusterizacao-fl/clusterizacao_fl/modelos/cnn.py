import torch
import torch.nn as nn
import torch.nn.functional as F


class CNNCifar10(nn.Module):
    """CNN do tutorial do PyTorch para o CIFAR-10: conv5(6) -> pool -> conv5(16) -> pool -> 120 -> 10.

    https://pytorch.org/tutorials/beginner/blitz/cifar10_tutorial.html
    """

    def __init__(self):
        super(CNNCifar10, self).__init__()
        self.conv1 = nn.Conv2d(3, 6, 5)
        self.pool = nn.MaxPool2d(2, 2)
        self.conv2 = nn.Conv2d(6, 16, 5)
        self.fc1 = nn.Linear(16 * 5 * 5, 120)
        self.fc2 = nn.Linear(120, 10)

    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = torch.flatten(x, 1)  # achata tudo menos o lote
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return x


class CNNCifar100(nn.Module):
    """CNN do CIFAR-100 (D-071): três blocos de convolução e duas camadas densas, sem BatchNorm.

    A BatchNorm atrapalha o FedAvg e os cossenos das atualizações `dW`, por isso não entra.
    """

    def __init__(self):
        super(CNNCifar100, self).__init__()
        self.conv1 = nn.Conv2d(3, 32, 3, padding=1)
        self.conv2 = nn.Conv2d(32, 64, 3, padding=1)
        self.conv3 = nn.Conv2d(64, 128, 3, padding=1)
        self.pool = nn.MaxPool2d(2, 2)
        self.relu = nn.ReLU()
        self.fc1 = nn.Linear(128 * 4 * 4, 256)
        self.fc2 = nn.Linear(256, 100)

    def forward(self, x):
        x = self.pool(self.relu(self.conv1(x)))
        x = self.pool(self.relu(self.conv2(x)))
        x = self.pool(self.relu(self.conv3(x)))
        x = x.view(x.shape[0], -1)
        x = self.relu(self.fc1(x))
        return self.fc2(x)
