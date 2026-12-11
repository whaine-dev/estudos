import time

nome = input('Qual o seu nome?')
valor = float(input('Qual o valor da compra?'))

print('carregando....')
time.sleep(2)



valor_original = print(f'R${valor}')


if valor > 1000: #bônus de 15%
    print('Parabéns, você ganhou 15% nas suas compras!')
    print(f'valor com bônus, R${valor - valor * 0.15:.2f}')

elif valor > 500: #bônus de 10%
    print('parabéns, você ganhou 10% nas suas compras!')
    print(f'valor com bônus, R${ valor - valor * 0.10:.2f}')

else:
    print('parabéns, você ganhou bônus de 5% nas suas compras!')
    print(f'valor com bônus, R${valor - valor * 0.05:.2f}')