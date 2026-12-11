import time

nome = input('Digite seu nome?')

login_c = 'kevinfeio123'
senha_c= '1ws57ry@#%#'

for tentativa in range(4):
    login = input('Digite a login:')
    senha = input('Digite a senha:')

    if login_c == login and senha_c == senha:
        print('carregando....')
        time.sleep(2)
        print('acesso permitido')
        break

    else:
        if tentativa <3:
            print(f'acesso negado, tente novamente, restam apenas {3 - tentativa} tentativas')

else:
    print('acesso bloqueado, contrate um adminstrador!')





