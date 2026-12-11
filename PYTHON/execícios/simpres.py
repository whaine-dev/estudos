
# exercício 1
nome = input(' diga o seu nome:')
print(f'Olá, {nome}! seja bem-vindo.')

# exercício 2
numero1 = float( input('digite um número:'))
numero2 = float( input('digite outro número:'))

soma = numero1 + numero2
print(f' A soma dos números é {soma}')

# exercício 3

idade = input(' qual é a sua idade?')

if int(idade) >= 18:
    print('você é maior de idade')
else:
    print('você é menor de idade')

# exercício 4 
numero_1 = float(input('digite um nùmero:'))
numero_2 = float(input('digite outro número:'))

if numero_1 > numero_2:
    print(f'{numero_1} é maior que {numero_2}')

elif numero_2 > numero_1:
    print(f'{numero_2} é maior que { numero_1}')

else:
    print('os números são iguais')

#exercício 5
for i in range( 1,6):
    print(i)

#exercício 6

senha_c = '123'

if senha_c == input('digite a senha:'):
    print('acesso permitido')
else:
    print('acesso negado')
