import math

a = float(input("digite um angulo: "))

an = math.radians(a)

s = math.sin(an)
c = math.cos(an)
t = math.tan(an)

print(f"Radianos é {an:.2f}")
print(f"O seno de {a} é {s:.2f}")
print(f"O cosseno de {a} é {c:.2f}")

if a == 90:
    print(f"{a} é uma angulo indefinido para tagente.")
elif a == 270:
    print(f"{a} é um angulo indefinido para tagente")

elif a == 450:
    print(f"{a} é um angulo indefinido para tagente")

else:
    print(print(f"A tangente de {a} é {t:.2f}"))