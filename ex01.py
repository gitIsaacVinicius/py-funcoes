# 1. Crie uma função para calcular as quatro operações da matemática (soma, subtração, divisão e
# multiplicação) sendo fornecidos 2 números e informando o resultado de cada operação

# def operacoes(n1, n2):
#     print(f'A soma é {n1 + n2}')
#     print(f'A subtração é {n1 - n2}')
#     print(f'A multiplicação é {n1 * n2}')
#     print(f'A divisão é {n1 / n2}')

# n1 = int(input('Digite o primeiro valor: '))
# n2 = int(input('Digite o segundo valor: '))

# operacoes(n1, n2)

# def soma(v1, v2):
#     return v1 + v2

# def subtracao(v1, v2):
#     return v1 - v2

# def multiplicacao (v1, v2):
#     return v1 * v2

# def divisao (v1, v2):
#     return v1 / v2

# res1 = soma(int(input()), )

def calc(n1, n2):
    soma = n1 + n2
    subtracao = n1 - n2
    multiplicacao = n1 * n2
    divisao = n1 / n2
    print(f'O resultado da soma é {soma:.1f}\nO resultado da subtração é {subtracao:.1f}\nO resultado da multiplicação é {multiplicacao:.1f}\nO resultado da divisão é {divisao:.1f}')
    return soma, subtracao, multiplicacao, divisao

n1 = float(input('Digite o primeiro valor: '))
n2 = float(input('Digite o segundo valor: '))

calc(n1, n2)