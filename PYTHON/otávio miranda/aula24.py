# Operadores in e not in
# Strings são iteráveis
#  0 1 2 3 4 5
#  O t á v i o
# -6-5-4-3-2-1

nome = 'whaine'

print(nome[2])
print(nome[-2])

# sem o not
print('wha' in nome) #in é um operador que verifica se um valor está presente em uma sequência, como uma string, lista, tupla, etc. Ele retorna True se o valor estiver presente e False caso contrário. No exemplo acima, 'wha' está presente na string 'whaine', então o resultado será True.
print('inea' in nome)

print(10 * '-')

#com o not
print('wha' not in nome)
print('inea' not in nome) #not in é o operador contrário do in, ou seja, ele verifica se um valor não está presente em uma sequência. Ele retorna True se o valor não estiver presente e False caso contrário. No exemplo acima, 'wha' está presente na string 'whaine', então o resultado será False, enquanto 'inea' não está presente, então o resultado será True.

print(10 * '-')

import time

nome = input('Digite o seu nome: ')
encontrar = input('Digite o que você quer encontrar: ')

print('carregando...')
time.sleep(2)

if encontrar in nome:
    print(f'{encontrar} está em {nome}')

else:
    print(f'{encontrar} não está em {nome}')