nome_do_produto = input('Digite o nome do produto: ')
valor_do_produto = float(input('Digite o valor do produto: R$'))
quantidade = int(input('Digite a quantidade:'))

valor = (valor_do_produto * quantidade)

if valor >= 500:
    desconto = valor * 0.10
    valor_final = valor - desconto
    print(f'o seu produto {nome_do_produto} ficou por R${valor_final} com o desconto de 10%')
else:
    falta = 500 - valor
    print(f'o seu produto { nome_do_produto} ficou por R$ {valor} sem desconto')
    print(f'coloque mais R${falta} em produtos para ter 10% de desconto')