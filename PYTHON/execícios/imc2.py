nome = input('qual o seu nome?')
idade = float (input('qual a sua idade?'))
altura = float(input('qual é a sua altura?'))
peso = float(input ('qual o seu peso?'))

imc = peso / altura ** 2

print('nome' )
print(f'idade: {idade} ')
print(f'IMC é: {imc:.1f}')

if idade < 18:
    print('você ainda é menor de idade')

elif idade < 200:
    print ('você é maior de idade')

else:
    print(idade)


if imc < 18.5:
    print( 'abaixo do peso')

elif imc <24.9:
    print('peso normal')

elif imc < 25:
    print('sobrepeso')

elif imc < 30: 
    print('obesidade')

else:
    print('obesidade extrema')