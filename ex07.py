# 7. Criar uma função para gerar uma matriz 10x10 (array) de forma aleatória.

import numpy as np

def matriz():
    arr = np.random.randint(1, 31, (10, 10))
    return arr

print('Matriz 10x10:')
print(matriz())