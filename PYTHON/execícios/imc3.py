print(' CALCULO DE IMC')

# pergunta principais

nome = input('Digite seu nome:')
peso = float(input('Digite seu peso:'))
altura = float(input('Digite sua altura:'))

# calculo do imc
imc = peso / ( altura ** 2)

print(30 * '-')

if imc <= 18.5:
    print(f'{nome}, o seu imc é {imc:.2f} e você está abaixo do peso.')

elif imc >= 18.6 and imc <= 24.9:
    print(f'{nome}, o seu imc é {imc:.2f} e você está com peso normal.')

elif imc >= 25 and imc <=29.9:
    print(f'{nome}, o seu imc é {imc:.2f} e você está com sobrepeso.')

elif imc >= 30 and imc <= 34.9:
    print(f'{nome}, o seu imc é {imc:.2f} e você está com obesidade grau 1.')

elif imc >= 35 and imc <= 39.9:
    print(f'{nome}, o seu imc é {imc:.2f} e você está com obesidade grau 2.')

else:
    print(f'{nome}, o seu imc é {imc:.2f} e o você está com obesidade grau 3.')