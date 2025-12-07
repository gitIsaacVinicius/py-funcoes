# 5. Faça uma função que informe a quantidade de dígitos de um determinado número inteiro informado
# pelo usuário.

def digitos(numero):
    #Converte o número para texto para que possamos contar. O abs() ignora o sinal de "-" de 
    # números negativos
    num_String = str(abs(numero))
    return len(num_String)

num = int(input('Informe um número: '))
contar_dig = digitos(num)

print(f'O número {num} tem {contar_dig} dígitos.')
