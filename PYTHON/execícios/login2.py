import time

login_c = 'keven'
senha_c = '123'

for tentative in range(3):
    login_d = input('Digite seu login:')
    senha_d = input('Digite sua senha:')

    if login_c == login_d and senha_c == senha_d:
        print('carregando...')
        time.sleep(2)
        print('acesso permitido')
        break
    else:
        print ('login ou senha incoreta, tente novamente')
        print (f'restan apenas {2 - tentative} tentativas')
else:
    print('acesso bloqueado, entre em contato com o suporte.')
