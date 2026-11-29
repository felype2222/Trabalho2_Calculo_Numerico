"""Método iterativo de Gauss-Jacobi (resolve o sistema S2)."""


class GaussJacobi:
    """Resolve A·x = b iterativamente, parando quando o erro for menor que epsilon."""

    # Limite de iterações, para não entrar em laço infinito se o método divergir
    MAX_ITERACOES = 10000

    def __init__(self, A, b, epsilon):
        self.A = A
        self.b = b
        self.epsilon = epsilon
        self.n = len(b)
        self.iteracoes = 0  # número de iterações realizadas
        self.erro = None  # erro da última iteração
        self.relatorioConvergencia = []  # (linha, |a_ii|, soma dos demais, passou?)

    def verificarConvergencia(self):
        """Critério das linhas: |a_ii| > soma dos |a_ij| (j != i), em todas as linhas.

        É uma condição suficiente (não necessária): se for satisfeita, o método
        converge para qualquer aproximação inicial. Retorna True ou False e guarda
        o resultado de cada linha em self.relatorioConvergencia.
        """
        self.relatorioConvergencia = []
        convergente = True

        for i in range(self.n):
            diagonal = abs(self.A[i][i])
            somaOutros = sum(abs(self.A[i][j]) for j in range(self.n) if j != i)
            passou = diagonal > somaOutros
            self.relatorioConvergencia.append((i + 1, diagonal, somaOutros, passou))
            if not passou:
                convergente = False

        return convergente

    def resolver(self):
        """Retorna a lista x com a solução aproximada."""
        # Sem elemento diagonal nulo não dá para isolar x_i na equação i
        if any(self.A[i][i] == 0 for i in range(self.n)):
            raise ValueError("Elemento diagonal nulo: reordene as linhas do sistema.")

        x = [0.0] * self.n  # aproximação inicial: vetor nulo
        self.iteracoes = 0

        while self.iteracoes < self.MAX_ITERACOES:
            # Jacobi: todos os x_novo[i] usam somente valores da iteração anterior (x)
            xNovo = [0.0] * self.n
            for i in range(self.n):
                soma = sum(self.A[i][j] * x[j] for j in range(self.n) if j != i)
                xNovo[i] = (self.b[i] - soma) / self.A[i][i]

            self.iteracoes += 1

            # Critério de parada: maior diferença absoluta entre duas iterações
            self.erro = max(abs(xNovo[i] - x[i]) for i in range(self.n))
            x = xNovo

            if self.erro < self.epsilon:
                return x

        raise RuntimeError(
            f"Não convergiu em {self.MAX_ITERACOES} iterações (erro = {self.erro})."
        )