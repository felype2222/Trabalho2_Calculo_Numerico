# Trabalho 2 – Cálculo Numérico (Tema 1: Ponte)

**UESPI – Floriano · Bacharelado em Ciência da Computação**
**Disciplina:** Cálculo Numérico (2026.2) · **Professora:** Suzana Matos França de Oliveira

## Integrantes

- Luis Felype de Souza Macedo
- Yuri Duarte Oliveira Dos Santos

## Descrição do problema

Uma pequena ponte está sendo analisada para a passagem de uma carga muito pesada. Os **pontos amostrais** são calculados pelo sistema linear **S1**, e a **pressão** em cada um deles é dada pelo sistema linear **S2**. O **ponto mais frágil** da ponte está na **média dos pontos amostrais**.

O programa:

1. Resolve **S1** pela **Eliminação de Gauss** (sem pivoteamento) e obtém os pontos amostrais.
2. Verifica a convergência e resolve **S2** pelo método de **Gauss-Jacobi**, obtendo as pressões.
3. Calcula a pressão no ponto mais frágil por **interpolação quadrática de Newton** (diferenças divididas), usando os 3 pontos amostrais mais próximos da média.

Todos os métodos foram implementados manualmente. Bibliotecas prontas só foram usadas para comparar resultados durante os testes.

## Estrutura do projeto

```
Trabalho2/
├── README.md
├── dados/
│   └── entrada.txt            # A1, b1, A2, b2 e epsilon
└── src/
    ├── main.py                # menu interativo
    ├── leitorArquivo.py       # leitura do arquivo de entrada
    ├── eliminacaoGauss.py     # Eliminação de Gauss (S1)
    ├── gaussJacobi.py         # Gauss-Jacobi (S2)
    └── interpolacaoNewton.py  # Interpolação de Newton
```

## Como executar

Requer apenas **Python 3** (nenhuma biblioteca externa). A partir da pasta do projeto:

```bash
python src/main.py
```

Também é possível informar outro arquivo de entrada:

```bash
python src/main.py caminho/para/outro_arquivo.txt
```

### Menu

| Opção | Ação |
|---|---|
| 1 | Eliminação de Gauss (S1): mostra os pontos amostrais |
| 2 | Gauss-Jacobi (S2): verifica a convergência e mostra as pressões, o número de iterações e o erro final |
| 3 | Interpolação de Newton: mostra o ponto mais frágil e sua pressão (e permite avaliar outro x) |
| 4 | Executa tudo em sequência |
| 5 | Altera o valor de epsilon |
| 0 | Sai do programa |

Se a opção 3 for escolhida antes das opções 1 e 2, o programa executa os métodos que faltam automaticamente.

## Formato do arquivo de entrada

O arquivo `dados/entrada.txt` traz o epsilon e as matrizes e vetores dos dois sistemas. Linhas iniciadas com `#` são comentários. Cada rótulo (`A1:`, `b1:`, `A2:`, `b2:`) é seguido dos valores separados por espaço, com uma linha da matriz por linha do arquivo:

```
epsilon: 1e-5
A1:
2 4 2 -5 7
...
b1:
57 99 -27 -17 37
```

## Métodos implementados

### Eliminação de Gauss (S1)
Escalona a matriz aumentada [A | b] até a forma triangular superior, sem troca de linhas, e resolve por substituição retroativa. Se algum pivô for nulo, o programa informa o erro, já que o método simples não consegue continuar.

### Gauss-Jacobi (S2)
Método iterativo que parte do vetor nulo e calcula cada novo xᵢ usando apenas os valores da iteração anterior. Antes de iterar, verifica o **critério das linhas** (|aᵢᵢ| > soma dos |aᵢⱼ|, com j ≠ i), condição suficiente para a convergência. A iteração para quando a maior diferença absoluta entre duas iterações consecutivas é menor que ε.

### Interpolação quadrática de Newton
Monta a tabela de diferenças divididas com 3 pontos e avalia o polinômio

P(x) = f[x₀] + f[x₀,x₁](x − x₀) + f[x₀,x₁,x₂](x − x₀)(x − x₁)

Como há 5 pontos amostrais, são escolhidos os 3 mais próximos da média.

## Resultado do teste padrão (ε = 10⁻⁵)

| Ponto amostral (x) | Pressão |
|---|---|
| 0 | 72 |
| 1 | 4 |
| 4 | 17 |
| 7 | 22 |
| 10 | 11 |

- Gauss-Jacobi convergiu em **22 iterações** (erro final ≈ 8,48·10⁻⁶).
- **Ponto mais frágil** (média dos pontos): **4,4**
- **Pressão no ponto mais frágil:** **≈ 18,1289**, com interpolação nos pontos (1; 4), (4; 17) e (7; 22).

As pressões obtidas pelo Gauss-Jacobi têm uma pequena imprecisão (por exemplo, 3,999999 no lugar de 4), por causa do critério de parada com ε = 10⁻⁵.

## Diagrama de classes

```mermaid
classDiagram
    class Menu {
        +dados
        +pontos
        +pressoes
        +executarGauss()
        +executarJacobi()
        +executarNewton()
        +executarTudo()
        +alterarEpsilon()
        +executar()
    }
    class LeitorArquivo {
        +caminho
        +ler() dict
    }
    class EliminacaoGauss {
        +A
        +b
        +n
        +resolver() list
    }
    class GaussJacobi {
        +A
        +b
        +epsilon
        +iteracoes
        +erro
        +relatorioConvergencia
        +verificarConvergencia() bool
        +resolver() list
    }
    class InterpolacaoNewton {
        +xs
        +ys
        +coeficientes
        +tabela
        +calcularDiferencasDivididas()
        +avaliar(x) float
    }
    Menu --> LeitorArquivo : lê os dados
    Menu --> EliminacaoGauss : resolve S1
    Menu --> GaussJacobi : resolve S2
    Menu --> InterpolacaoNewton : interpola
```