# 8. Faça um programa que tenha uma lista pronta chamada números e duas funções chamadas
# sorteia() e somaPar(). A primeira função vai sortear 5 números da lista e vai colocá-los em outra lista
# e a segunda função vai mostrar a soma entre todos os valores pares sorteados pela função anterior.
# (Utilize o import Random e a função sorteados ficará parcialmente: sorteados =
# random.sample(lista, 5)).

import numpy as np
import random

numeros = np.random.randint(1, 31, 20).tolist()
print(f'Lista de números: {numeros}')

def sorteia():
    numSorteados = random.sample(numeros, 5)
    print(f"Os números sorteados foram: {numSorteados}")
    return numSorteados

def somaPar(listaNumPar):
    soma = 0
    parEncontrado = []
    for num in listaNumPar:
        if num % 2 == 0:
            soma += num
            parEncontrado.append(num)
    print(f"Números pares encontrados: {parEncontrado}")
    print(f"Soma dos números pares: {soma}")
    return soma

sorteado = sorteia()
somaPar(sorteado)


