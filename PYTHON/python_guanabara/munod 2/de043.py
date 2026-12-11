altura = int(input("Digite sua altura: "))
peso = float(input("Digite seu peso: "))

imc = peso / (pow(altura, 2))

if imc < 18.5:
    print("abaixo do peso")
elif imc >= 18.5 and imc <= 24.9:
    print("peso ideal")

elif imc >= 25 and imc <= 29.9:
    print("sobrepeso")

elif imc >= 30 and imc <= 39.9:
    print("obesidade")
else:
    print("obesidade mórbida")