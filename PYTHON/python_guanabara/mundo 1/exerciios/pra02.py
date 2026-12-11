import math
 
n1 = float(input("Digite o valor: "))

r = math.sqrt(n1)
c = n1 ** (1/3)

print(f"raiz: {r:.2f}")
print(f"raiz cubica: {c:.2f}")

if n1 % 2 == 0:
    print(f"O número {n1} é impar")

else:
    print(f"O número {n1} é par")
