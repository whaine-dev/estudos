import math


print("formula: a^2 = b^2 + c^2")

c1 = float(input("Digite o valor do cateto 1: "))
c2 = float(input("Digite o valor do cateto 2: "))


ca = math.pow(c1, 2)
co = math.pow(c2, 2)

c = ca + co
raiz = math.sqrt(c)

hi = math.hypot(c1, c2) #já faz todos os cálculos ditero

print(f"x^ = {c1} + {c2}")
print(f"x^ = {ca} + {co}")
print(f"x^ = {c}")
print(f"x = {raiz:.2f}")
print(f"valor da hipotenusa: {raiz:.2f}")
print(f"{hi:.2f}")
