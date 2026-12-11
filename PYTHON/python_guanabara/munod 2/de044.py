valor = float(input("Digite o valor a ser pago: "))

print("Escolha uma forma de pagamento")

print("1 - dinheiro/cheque")
print("2 - cartãoa vista")
print("3 - cartão 2x")
print("4 - cartão 3x")

opçao = input("escolha uma opção: ")

if opçao == "1":
    desconto = valor - (valor * 0.10)
    print(f"valor com desconto de 10% a ser pago: R${desconto}")
elif opçao == "2":
    desconto2 = valor - (valor * 0.05)
    print(f"valor com desconto de 5% a ser pago: R${desconto2}")
elif opçao == "3":
    dividido = valor / 2
    print(f"O valor ficou dividido em 2 parcelas de: R${dividido}")
elif opçao == "4":
    dividido2 = (valor / 3) * 0.20 + (valor / 3)
    print(f"O valor ficou dividido em 3 parcelas com 20% de juros: R${dividido2}")
else:
    print("Essa opção não existe")