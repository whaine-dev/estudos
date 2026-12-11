import time

saldo = 1000
senha_C = '123'

print('bem vindo ao caixa eletrônico')
print('insira o cartão e digite a senha')

for tentative in range(3):
    senha_D =  input('digite a senha: ')
    if senha_C == senha_D:
        print('carregando...')
        time.sleep(1)
        print('Acesso permitido')
        if saldo:
            saque = float(input('adicione o valor so saque: '))
        valor = saldo - saque
        print('carregando o saque...')
        time.sleep(2)
        print(f'saque R${saque:.2f} liberado')
    else:
        if tentative == 2:
            print('cartão bloqueado')
