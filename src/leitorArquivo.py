"""Leitura dos dados de entrada (A1, b1, A2, b2 e epsilon) a partir de arquivo."""


class LeitorArquivo:
    """Lê o arquivo de entrada e devolve as matrizes, vetores e a precisão.

    Formato esperado do arquivo:
      - linhas iniciadas com '#' e linhas em branco são ignoradas;
      - 'epsilon: 1e-5' define a precisão (valor na mesma linha do rótulo);
      - 'A1:', 'b1:', 'A2:', 'b2:' abrem um bloco, e as linhas seguintes trazem
        os valores separados por espaço (uma linha da matriz por linha do arquivo).
    """

    # Rótulos obrigatórios do arquivo (além de epsilon)
    ROTULOS = ("A1", "b1", "A2", "b2")

    def __init__(self, caminho):
        self.caminho = caminho

    def ler(self):
        """Retorna um dicionário com as chaves: epsilon, A1, b1, A2, b2.

        - epsilon: float
        - A1, A2: matrizes (lista de listas de float)
        - b1, b2: vetores (lista de float)
        """
        blocos = self._lerBlocos()

        # epsilon vem na mesma linha do rótulo, então é tratado à parte
        if "epsilon" not in blocos:
            raise ValueError("Rótulo 'epsilon' não encontrado no arquivo.")
        epsilon = float(blocos["epsilon"][0][0])
        if epsilon <= 0:
            raise ValueError("epsilon deve ser positivo.")

        dados = {"epsilon": epsilon}

        # Matrizes: todas as linhas do bloco; vetores: todos os valores em uma lista
        for rotulo in self.ROTULOS:
            if rotulo not in blocos:
                raise ValueError(f"Rótulo '{rotulo}' não encontrado no arquivo.")
            linhas = blocos[rotulo]
            if rotulo.startswith("A"):
                dados[rotulo] = linhas
            else:
                dados[rotulo] = [valor for linha in linhas for valor in linha]

        self._validarDimensoes(dados)
        return dados

    def _lerBlocos(self):
        """Percorre o arquivo e agrupa as linhas numéricas sob cada rótulo."""
        blocos = {}
        rotuloAtual = None

        with open(self.caminho, "r", encoding="utf-8") as arquivo:
            for numero, linha in enumerate(arquivo, start=1):
                linha = linha.strip()

                # Ignora comentários e linhas em branco
                if not linha or linha.startswith("#"):
                    continue

                # Linha de rótulo: 'nome:' (com ou sem valor depois dos dois pontos)
                if ":" in linha:
                    rotulo, resto = linha.split(":", 1)
                    rotuloAtual = rotulo.strip()
                    blocos[rotuloAtual] = []
                    if resto.strip():
                        blocos[rotuloAtual].append(self._converter(resto, numero))
                    continue

                # Linha de valores: pertence ao último rótulo aberto
                if rotuloAtual is None:
                    raise ValueError(f"Linha {numero}: valores antes de qualquer rótulo.")
                blocos[rotuloAtual].append(self._converter(linha, numero))

        return blocos

    @staticmethod
    def _converter(texto, numeroLinha):
        """Converte uma linha de texto em lista de float."""
        try:
            return [float(valor) for valor in texto.split()]
        except ValueError:
            raise ValueError(f"Linha {numeroLinha}: valor não numérico em '{texto.strip()}'.")

    @staticmethod
    def _validarDimensoes(dados):
        """Confere se as matrizes são quadradas e compatíveis com os vetores."""
        for indice in ("1", "2"):
            A = dados["A" + indice]
            b = dados["b" + indice]
            n = len(A)
            if any(len(linha) != n for linha in A):
                raise ValueError(f"A{indice} deve ser uma matriz quadrada.")
            if len(b) != n:
                raise ValueError(f"b{indice} deve ter {n} elementos (tem {len(b)}).")