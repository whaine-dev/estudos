contador = 1
tabuada = 10

while contador >= 10:
    print(tabuada, 'x', contador,'=', contador * tabuada)
    contador += 1

n_f = 1

while n_f <= 10:
    print(n_f)
    n_f +=1

n_t = 10 

while n_t >= 1:
    print(n_t)
    n_t -= 1

nome = ''

while nome == '':
    nome = input('digite seu nome:')

print(f'olá, meu nome é {nome}!')

soma = 0
contador = 1 
while contador <= 3:
    numero = int(input('digite um número:'))
    soma += numero
    contador += 1
print('soma:', soma)

usuario = ''
senha = ''

while usuario != 'abc' or senha != '123':
     usuario = input('digite seu usuario:')
     senha = input('digite sua senha: ')

print('login correto')

  


