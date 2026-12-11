dm = float(input("Digite a distância da viagem: "))

if dm <= 200:
    valor1 = dm * 0.50
    print(f"Valor da viagem: R${valor1}")
else:
    valor2 = dm * 0.45
    print(f"Valor da da viagem longa: R${valor2}")
