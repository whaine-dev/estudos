import time

print('CAIXA ELETRONICO')
print('SEJA BEM VINDO')

print('insira o cartão:')
print('carregando...')
time.sleep(1)

login_c = 'keven'
senha_c = '123'

for tentative in range (3):

    login_d = input('digite seu login:')
    senha_d = input('Digite sua senha:')

    if login_c == login_d and senha_c == senha_d:

        print('1 saque')
        print('2 depositar')
        print('3 extrato')  

        função = input('Digite o número que você deseja:')
        login_c = 'keven'
        senha_c = '123'
        saldo = 500

        if função == '1':

            saque = float(input('digite o valor que deseja sacar:'))
          

            if saque <= 500:

                saldo_a = 500 - saque
                print('saque efetuaco com sucesso!')
                print(f'saldo atual da conta R${saldo_a:.2f}')
                print('retire o cartão')
            
            else:
                print('saldo insuficiente!')
                

        elif função == '2':
            deposito = float(input('Digite o valor que deseja depositar:'))
            print('caregando...')
            time.sleep(2)
            saldo_s = saldo + deposito
            print('deposito realizado com susseso!')
            print(f'seu saldo atual é R${saldo_s}')
            print('retire o cartão')


        elif função == '3':
            print(f'saldo da conta R${saldo}')
            print('retire o cartão')

        break

    else:
        print(f'senha incorreta, restão apenas {2 - tentative } tente novamente')
else:
    print('conta bloqueada, fale com o suporte!')
        
