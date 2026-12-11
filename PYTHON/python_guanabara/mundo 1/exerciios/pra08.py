from math import pow
from time import sleep


def linha():
    print("=" * 30)

def tempo():
    print("carregando...")
    sleep(3)


linha()
print("CALCULADORA DE IMC")
print("")
n = input("Digite seu nome: ")
a = float(input("Digite sua altura: "))
p = float(input("Digite seu peso: "))

linha()

imc = p / (pow(a, 2) )

if imc <= 18.4:
    print(f"A paciente {n} estar abaixo do peso")
    print(f"IMC: {imc:.2f}")
    linha()
elif imc >= 18.5 and imc <= 24.99:
    print(f"A paciente {n} estar com peso normal")
    print(f"IMC: {imc:.2f}")
    linha()
elif imc >= 25 and imc <= 29.99:
    print(f"A paciente {n} estar com excesso de peso 1")
    print(f"IMC: {imc:.2f}")
    linha()
elif imc >= 30 and imc <= 34.9:
    print(f"A paciente {n} estar com obesidade grau 1")
    print(f"IMC: {imc:.2f}")
    linha()
elif imc >= 35 and imc <= 39.9:
    print(f"A paciente {n} estar com obesidade grau 2")
    print(f"IMC: {imc:.2f}")
    linha()
else:
    print(f"A paciente {n} estar com obesidade mórbida")
    print(f"IMC: {imc:.2f}")
    linha()