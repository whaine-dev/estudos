'''Crie um programa que funcione assim:

O sistema tem uma senha correta = "1234".

O usuário pode tentar digitar a senha até 3 vezes.

Se acertar:

Pergunte quanto ele deseja sacar.

Se o valor for maior que 1000, cobre taxa de 5%.


Caso contrário, saque normal.

Mostre o valor final entregue.

Se errar as 3 tentativas:

Mostrar: "Cartão bloqueado

ALTERNATIVAS: SAQUE, PAGAMENTO E DEPOSITO"'''

import time

print('BEM VINDO AO CAIXA ELETRONICO')
print('insira o cartao e digite a senha')

senha_P = '123'
saldo = 1500

for tentativas in range(3):
    senha_A = input('Digite sua senha: ')

    if senha_P == senha_A:
        print('carregando....')
        time.sleep(1.25)
        print('Acesso permitido')

        print('Digite as opcoes desejadas:')
        print('1 - saque')
        print('2 - pagamento de boleto')
        print('3 - deposito')
        opcao = input('Qual opcao desejada? ')

        if opcao == '1':
            print('SAQUE')
            saque = float(input('Adicione o valor do saque: '))
            valor = saque - saque * 0.05

            print('carregando o saque...')
            time.sleep(2)

            for senha_do_saque in range(3):
                senha_confirma = input('Digite a senha para liberar o valor: ')
                if senha_confirma == senha_P:
                    print('carregando...')
                    time.sleep(1)
                    print(f'saque R${valor:.2f} liberado')
                    print('Retire o cartão')
                    break
                else:
                    print(f'acesso negado, restam {2 - senha_do_saque} tentativas')
            else:
                print('cartao bloqueado')

        elif opcao == '2':
            print('PAGAMENTO DE BOLETO')
            boleto = float(input('adicione o valor do boleto: '))

            print('carregando...')
            time.sleep(1)

            for p_boleto in range(2):
                senha_confirma = input('Digite a senha: ')
                if senha_confirma == senha_P:
                    print('Pagamento realizado com sucesso!')
                    print('Retire o cartão')
                    break
                else:
                    print(f'senha incorreta, restam {1 - p_boleto} tentativas')
            else:
                print('cartao bloqueado')

        elif opcao == '3':
            print('DEPOSITO')
            deposito = float(input('Qual o valor do deposito? '))

            print('carregando....')
            time.sleep(1)

            for d_tentativa in range(2):
                senha_confirma = input('Digite a senha: ')
                if senha_confirma == senha_P:
                    print('Deposito concluido')
                    print('Retire o cartão')
                    break
                else:
                    print(f'senha incorreta, restam {1 - d_tentativa} tentativas')
            else:
                print('cartao bloqueado')

        else:
            print('Opcao invalida.')

        break

    else:
        print(f'acesso negado, restam {2 - tentativas} tentativas')

else:
    print('cartao bloqueado')