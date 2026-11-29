"""Tema 1 - Ponte: menu interativo para executar os métodos numéricos."""
import os
import sys

from leitorArquivo import LeitorArquivo
from eliminacaoGauss import EliminacaoGauss
from gaussJacobi import GaussJacobi
from interpolacaoNewton import InterpolacaoNewton

# Caminho padrão do arquivo de entrada, relativo a este script (funciona de qualquer pasta).
# Também é possível passar outro arquivo na linha de comando: python src/main.py outro.txt
CAMINHO_PADRAO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "..", "dados", "entrada.txt")


def selecionarPontosProximos(pares, alvo, quantidade=3):
    """Escolhe os 'quantidade' pares (x, y) mais próximos de 'alvo', ordenados por x."""
    maisProximos = sorted(pares, key=lambda par: abs(par[0] - alvo))[:quantidade]
    return sorted(maisProximos)


class Menu:
    """Guarda os dados e os resultados já calculados e executa as opções do menu."""

    def __init__(self, caminho):
        """Lê o arquivo de entrada; os resultados começam vazios."""
        self.dados = LeitorArquivo(caminho).ler()
        self.pontos = None    # solução de S1 (pontos amostrais)
        self.pressoes = None  # solução de S2 (pressões)

    # ---------- Opção 1: Eliminação de Gauss (S1) ----------
    def executarGauss(self):
        """Resolve S1 por Eliminação de Gauss e guarda os pontos amostrais."""
        print("\n=== Eliminação de Gauss (S1) ===")
        self.pontos = EliminacaoGauss(self.dados["A1"], self.dados["b1"]).resolver()
        print("Pontos amostrais (solução de S1):")
        for i, x in enumerate(self.pontos, start=1):
            print(f"  x{i} = {x:.6f}")

    # ---------- Opção 2: Gauss-Jacobi (S2) ----------
    def executarJacobi(self):
        """Verifica a convergência, resolve S2 por Gauss-Jacobi e guarda as pressões."""
        print("\n=== Gauss-Jacobi (S2) ===")
        jacobi = GaussJacobi(self.dados["A2"], self.dados["b2"], self.dados["epsilon"])
        convergente = jacobi.verificarConvergencia()

        print("Verificação de convergência (critério das linhas):")
        for linha, diagonal, soma, passou in jacobi.relatorioConvergencia:
            situacao = "ok" if passou else "falhou"
            print(f"  Linha {linha}: |a_ii| = {diagonal:g} > "
                  f"soma dos demais = {soma:g}? {situacao}")
        if convergente:
            print("Critério satisfeito: o método converge.")
        else:
            print("Atenção: critério não satisfeito; a convergência não é garantida.")

        self.pressoes = jacobi.resolver()
        print(f"Precisão (epsilon): {self.dados['epsilon']:g} | "
              f"Iterações: {jacobi.iteracoes} | Erro final: {jacobi.erro:.2e}")
        print("Pressões (solução de S2):")
        for i, y in enumerate(self.pressoes, start=1):
            print(f"  y{i} = {y:.6f}")

    # ---------- Opção 3: Interpolação de Newton ----------
    def executarNewton(self):
        """Interpola (Newton, grau 2) a pressão no ponto mais frágil da ponte.

        O ponto mais frágil é a média dos pontos amostrais. Como há 5 pontos e a
        interpolação quadrática usa 3, são escolhidos os 3 mais próximos da média.
        """
        # A interpolação precisa dos resultados de S1 e S2: calcula os que faltarem
        if self.pontos is None:
            print("\n(Pontos amostrais ainda não calculados: executando Gauss primeiro.)")
            self.executarGauss()
        if self.pressoes is None:
            print("\n(Pressões ainda não calculadas: executando Gauss-Jacobi primeiro.)")
            self.executarJacobi()

        print("\n=== Interpolação quadrática de Newton ===")
        pares = sorted(zip(self.pontos, self.pressoes))
        print("Pontos amostrais ordenados e pressões:")
        for x, y in pares:
            print(f"  x = {x:8.4f}  ->  pressão = {y:10.4f}")

        # Ponto mais frágil = média dos pontos amostrais
        pontoFragil = sum(self.pontos) / len(self.pontos)
        escolhidos = selecionarPontosProximos(pares, pontoFragil)
        interpolacao = InterpolacaoNewton([x for x, _ in escolhidos],
                                          [y for _, y in escolhidos])
        interpolacao.calcularDiferencasDivididas()

        print("\nPontos usados:", ", ".join(f"({x:.4f}; {y:.4f})" for x, y in escolhidos))
        print("Coeficientes (diferenças divididas):",
              ", ".join(f"{c:.6f}" for c in interpolacao.coeficientes))
        print("\n=== Ponto mais frágil da ponte ===")
        print(f"Posição (média dos pontos amostrais): {pontoFragil:.4f}")
        print(f"Pressão no ponto mais frágil: {interpolacao.avaliar(pontoFragil):.4f}")

        # Opcional: avaliar o mesmo polinômio em outro ponto
        resposta = input("\nAvaliar a pressão em outro ponto? "
                         "Digite x (Enter para voltar): ").strip()
        if resposta:
            try:
                x = float(resposta.replace(",", "."))
                print(f"P({x:g}) = {interpolacao.avaliar(x):.4f}")
            except ValueError:
                print("Valor inválido.")

    # ---------- Opção 4: executar tudo ----------
    def executarTudo(self):
        """Executa Gauss, Gauss-Jacobi e Newton em sequência."""
        self.executarGauss()
        self.executarJacobi()
        self.executarNewton()

    # ---------- Opção 5: alterar epsilon ----------
    def alterarEpsilon(self):
        """Pede um novo epsilon e invalida as pressões calculadas com o anterior."""
        atual = self.dados["epsilon"]
        resposta = input(f"Epsilon atual = {atual:g}. Novo valor (ex.: 1e-6): ").strip()
        try:
            novo = float(resposta.replace(",", "."))
            if novo <= 0:
                raise ValueError
        except ValueError:
            print("Valor inválido: o epsilon deve ser um número positivo.")
            return
        self.dados["epsilon"] = novo
        self.pressoes = None  # as pressões antigas foram calculadas com outra precisão
        print(f"Epsilon alterado para {novo:g}. Execute o Gauss-Jacobi novamente.")

    def exibir(self):
        """Imprime as opções do menu."""
        print("\n" + "=" * 46)
        print("  TEMA 1 - PONTE  |  Cálculo Numérico")
        print("=" * 46)
        print("  1 - Eliminação de Gauss (S1)")
        print("  2 - Gauss-Jacobi (S2)")
        print("  3 - Interpolação de Newton (ponto mais frágil)")
        print("  4 - Executar tudo")
        print("  5 - Alterar epsilon")
        print("  0 - Sair")
        print("=" * 46)

    def executar(self):
        """Laço principal: lê a opção escolhida e chama o método correspondente."""
        opcoes = {
            "1": self.executarGauss,
            "2": self.executarJacobi,
            "3": self.executarNewton,
            "4": self.executarTudo,
            "5": self.alterarEpsilon,
        }
        while True:
            self.exibir()
            try:
                escolha = input("Escolha uma opção: ").strip()
            except EOFError:
                break
            if escolha == "0":
                print("Encerrando.")
                break
            if escolha not in opcoes:
                print("Opção inválida.")
                continue
            try:
                opcoes[escolha]()
            except (ValueError, RuntimeError) as erro:
                # Erros dos métodos (pivô nulo, não convergência etc.)
                print(f"Erro: {erro}")


def main():
    """Carrega o arquivo de entrada e inicia o menu."""
    caminho = sys.argv[1] if len(sys.argv) > 1 else CAMINHO_PADRAO
    try:
        menu = Menu(caminho)
    except (OSError, ValueError) as erro:
        print(f"Não foi possível ler o arquivo de entrada: {erro}")
        return
    menu.executar()


if __name__ == "__main__":
    main()