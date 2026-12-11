from math import cos, sin, tan, radians

n1 = float(input("digite o angulo para descobrir o seno, cosseno e tangente: "))

a = radians(n1)

s = sin(a)
c = cos(a)
t = tan(a)

print(f"valor de {n1}° em sen é: {s:.2f}")
print(f"valor de {n1}° em cos é: {c:.2f}")
print(f"valor de {n1}° em tag é: {t:.2f}")