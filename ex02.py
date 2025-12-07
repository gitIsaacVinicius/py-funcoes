# 2. Criar uma função para retornar se um número se é par ou ímpar

def par_ou_impar(numero):
    if numero % 2 == 0:
        return (f'O número {numero} é par')
    else:
        return (f'O número {numero} é ímpar')

print(par_ou_impar(int(input('Digite um número: '))))