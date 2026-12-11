import time

entrada = input('[E]ntrar [S]air: ')
senha_D = input('senha: ')

senha_P = '12345'

print('carregando....')
time.sleep(2)

if (entrada == 'E' or entrada == 'e') and senha_P == senha_D:
    print('Entrar')

else:
    print('sair')

print(True and 0 and True)