c = int(input("digite em qual a opção você que converter em Metros: "))

print("1 - centimetros")
print("2 - milímetros")

if c == 1:
    m1 = float(input("digite o valor em M para converter em cm: "))
    cm = m1 * 100
    print(f"valor cm: {cm}")

elif c == 2:
    m2 = float(input("digite o valor em M para converter em mm: "))
    mm = m2 * 1000
    print(f"valor em mm {mm}")

else: 
    print("Opcão digitada não existe, tente novamnete!")