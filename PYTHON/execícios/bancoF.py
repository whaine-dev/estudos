import time

print('CAIXA ELETRONICO')
print('SEJA BEM VINDO')

login_c = 'keven'
senha_c = '123'
saldo = 500

for tentativa in range(3):
    login_d = input('Digite seu login: ')
    senha_d = input('Digite sua senha: ')

    if login_c == login_d and senha_c == senha_d:
        print('Acesso permitido')

        while True:
            print('\n--- MENU ---')
            print('1 - Saque')
            print('2 - Depositar')
            print('3 - Extrato')
            print('4 - Sair')

            funcao = input('Escolha uma opção: ')

            if funcao == '1':
                saque = float(input('Digite o valor do saque: '))

                if saque >= 500:
                    saldo = 500 - saque
                    print('Saque realizado com sucesso!')
                    print(f'Saldo atual: R${saldo:.2f}')
                else:
                    print('Saldo insuficiente')

            elif funcao == '2':
                deposito = float(input('Digite o valor do depósito: '))
                saldo = deposito
                print('Depósito realizado com sucesso!')
                print(f'Saldo atual: R${saldo:.2f}')

            elif funcao == '3':
                print(f'Saldo da conta: R${saldo:.2f}')

            elif funcao == '4':
                print('Saindo...')
                continue

            else:
                print('Opção inválida')

        break

    else:
        print(f'Senha incorreta. Restam {3 - tentativa} tentativas')

else:
    print('Conta bloqueada')