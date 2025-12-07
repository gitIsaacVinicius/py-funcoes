# 4. Faça um programa que tenha uma função chamada área(), que receba as dimensões de um terreno
# retangular (largura e comprimento) e mostre a área do terreno.

def area(largura, comprimento):
    area_terreno = largura * comprimento
    print(f'A área de um terreno com {largura}m de largura e {comprimento}m de comprimento é de {area_terreno:.2f}m²')

larg_terreno = float(input('Informe a largura do terreno: '))
comp_terreno = float(input('Informe o comprimento do terreno: '))

area(larg_terreno, comp_terreno)
