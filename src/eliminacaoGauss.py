"""Eliminação de Gauss simples, sem pivoteamento (resolve o sistema S1)."""


class EliminacaoGauss:
    """Resolve A·x = b por escalonamento e substituição retroativa."""

    # Valor abaixo do qual um pivô é considerado nulo
    TOLERANCIA = 1e-12

    def __init__(self, A, b):
        self.A = [linha[:] for linha in A]  # cópias, para não alterar os originais
        self.b = b[:]
        self.n = len(b)

    def resolver(self):
        """Retorna a lista x com a solução do sistema."""
        # Matriz aumentada [A | b]: cada linha recebe o termo independente no final
        M = [self.A[i][:] + [self.b[i]] for i in range(self.n)]

        self._escalonar(M)
        return self._substituicaoRetroativa(M)

    def _escalonar(self, M):
        """Transforma M em triangular superior, sem troca de linhas."""
        n = self.n

        for k in range(n - 1):
            # Sem pivoteamento: o pivô é sempre o elemento da diagonal M[k][k].
            # Se ele for nulo, o método simples não consegue continuar.
            if abs(M[k][k]) < self.TOLERANCIA:
                raise ValueError(
                    f"Pivô nulo na posição ({k + 1}, {k + 1}): "
                    "a eliminação de Gauss sem pivoteamento não pode continuar."
                )

            # Elimina os elementos abaixo do pivô: Li <- Li - m * Lk
            for i in range(k + 1, n):
                multiplicador = M[i][k] / M[k][k]
                for j in range(k, n + 1):
                    M[i][j] -= multiplicador * M[k][j]
                M[i][k] = 0.0  # zera exatamente, sem resíduo de arredondamento

        # O último pivô também precisa ser diferente de zero
        if abs(M[n - 1][n - 1]) < self.TOLERANCIA:
            raise ValueError(
                f"Pivô nulo na posição ({n}, {n}): o sistema não tem solução única."
            )

    def _substituicaoRetroativa(self, M):
        """Resolve o sistema triangular superior de baixo para cima."""
        n = self.n
        x = [0.0] * n

        for i in range(n - 1, -1, -1):
            # x_i = (b_i - soma(a_ij * x_j para j > i)) / a_ii
            soma = sum(M[i][j] * x[j] for j in range(i + 1, n))
            x[i] = (M[i][n] - soma) / M[i][i]

        return x