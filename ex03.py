# 3. Faça um programa que tenha uma função chamada maior(), que receba vários parâmetros com
# valores inteiros. Seu programa tem que analisar todos os valores e dizer qual deles é o maior.

import numpy as np

def maior(*numeros):
    valores = np.array(numeros)
    maior_valor = np.max(valores)
    
    return maior_valor

valores_aleatorios = np.random.randint(1, 21, 10)

resultado = maior(*valores_aleatorios)

print(f"Os valores analisados foram: {valores_aleatorios}")
print(f"O maior valor é: {resultado}")