
a = int(input("Digite uma razão aritimetica: "))
t = int(input("Digite valor dos termos: "))
d = t + (10 - 1) * a

for i in range(t, d, a):
    print(i, end=' -> ')
print("fim")