import random


class Disponibilidade:
    """Disponibilidade de cada cliente, com retorno (dropout do `--drop`). Sem torch, então testa-se sem GPU.

    A cada rodada, todo cliente disponível cai com probabilidade `drop` e fica fora `L ~ U{1, ..., rodadas}` rodadas
    (a rodada da queda conta). A rodada seguinte a uma ausência é de retorno: o cliente está disponível e não é
    sorteado para cair. Assim, duas ausências nunca são vizinhas e ninguém fica fora mais de `rodadas` rodadas seguidas.
    """

    def __init__(self, n, drop, rodadas, seed):
        if not 0 <= drop < 1:
            raise ValueError("drop precisa estar em [0, 1), recebeu {}".format(drop))
        if rodadas < 1:
            raise ValueError("rodadas precisa ser >= 1, recebeu {}".format(rodadas))
        self.n = n
        self.drop = drop
        self.rodadas = rodadas
        self.rng = random.Random("drop-{}".format(seed))  # gerador próprio: o global não é consumido
        self.ausencia_restante = [0] * n  # rodadas de ausência que faltam depois da atual
        self.em_retorno = [False] * n  # a rodada atual é a de retorno do cliente

    def avancar(self):
        """Avança uma rodada (chame uma vez por rodada, a primeira inclusive). Devolve `disponivel[c]` de cada cliente."""
        disponivel = [True] * self.n
        if self.drop == 0:
            return disponivel
        for c in range(self.n):
            if self.ausencia_restante[c] > 0:
                disponivel[c] = False
                self.ausencia_restante[c] -= 1
                self.em_retorno[c] = self.ausencia_restante[c] == 0
            elif self.em_retorno[c]:
                self.em_retorno[c] = False
            elif self.rng.random() < self.drop:
                duracao = self.rng.randint(1, self.rodadas)
                disponivel[c] = False
                self.ausencia_restante[c] = duracao - 1
                self.em_retorno[c] = duracao == 1
        return disponivel
