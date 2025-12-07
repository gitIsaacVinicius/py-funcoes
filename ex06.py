# 6. Faça uma função chamada somaImposto. A função possui dois parâmetros :
# a) taxaImposto, que é a porcentagem de imposto sobre vendas
# b) custo, que é o custo de um item antes do imposto.
# A função retorna o valor de custo alterado para incluir o imposto sobre vendas.

def somaImposto(custo, taxaImposto):
    precoFinal = custo + (custo * (taxaImposto / 100))
    print(f'O custo do item é R${custo}. Com uma taxa de impostos de {taxaImposto}%, o custo final é de R${precoFinal:.2f}.')

valor = (float(input('Informe o valor do item em R$: ')))
imposto = (float(input('Informe a porcentagem de impostos sobre o produto: ')))

somaImposto(valor, imposto)
