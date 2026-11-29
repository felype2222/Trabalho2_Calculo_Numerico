"""Interpolação polinomial de Newton (diferenças divididas), grau 2."""


class InterpolacaoNewton:
    """Monta o polinômio de Newton com 3 pontos e avalia em um valor de x."""

    def __init__(self, xs, ys):
        if len(xs) != len(ys):
            raise ValueError("xs e ys devem ter o mesmo tamanho.")
        if len(xs) != 3:
            raise ValueError("A interpolação quadrática usa exatamente 3 pontos.")
        if len(set(xs)) != len(xs):
            raise ValueError("Os pontos x devem ser distintos.")

        self.xs = xs
        self.ys = ys
        self.coeficientes = []  # f[x0], f[x0,x1], f[x0,x1,x2]
        self.tabela = []  # tabela completa de diferenças divididas (para exibir)

    def calcularDiferencasDivididas(self):
        """Preenche self.coeficientes com a tabela de diferenças divididas.

        Ordem 0: f[xi] = yi
        Ordem k: f[xi..xi+k] = (f[xi+1..xi+k] - f[xi..xi+k-1]) / (xi+k - xi)
        Os coeficientes do polinômio são o primeiro elemento de cada coluna.
        """
        n = len(self.xs)
        coluna = self.ys[:]  # coluna da ordem 0
        self.tabela = [coluna]

        for k in range(1, n):
            # Cada nova coluna tem um elemento a menos que a anterior
            coluna = [
                (coluna[i + 1] - coluna[i]) / (self.xs[i + k] - self.xs[i])
                for i in range(n - k)
            ]
            self.tabela.append(coluna)

        self.coeficientes = [coluna[0] for coluna in self.tabela]

    def avaliar(self, x):
        """Retorna P(x) = c0 + c1(x - x0) + c2(x - x0)(x - x1)."""
        if not self.coeficientes:
            self.calcularDiferencasDivididas()

        resultado = self.coeficientes[0]
        produto = 1.0  # (x - x0)(x - x1)... acumulado termo a termo

        for k in range(1, len(self.coeficientes)):
            produto *= x - self.xs[k - 1]
            resultado += self.coeficientes[k] * produto

        return resultado