nome = input('Qual o seu nome? ')

nomen = int(len(nome))

if nomen <= 4:
    print('seu nome é curto')

elif nomen >=5 and nomen <= 6:
    print('seu nome é mormal')

else:
    print('seu nome é muito grande')
    