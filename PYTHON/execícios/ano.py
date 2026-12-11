import time

nome = input('Qual o seu nome?')
ano_n = int(input('Qual o seu ano de nascimento?'))
ano_a = int(input('Qual o ano atual?'))

idade = ano_a - ano_n

print('caregando informaçãos....')
time.sleep(2)

if idade >=60:
    print(f'com a sua {idade} de idade você já é um idoso')

elif idade >=18 and idade <=59:
    print(f'com a sua {idade} de idade você já é uma adulto')

elif idade >12 and idade <18:
    print(f'com a sua {idade} de idade você já é um adolescente')

else:
    print(f'com a sua {idade} de idade você já é uma criança')