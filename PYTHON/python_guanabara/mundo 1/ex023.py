numero = int(input("Digite 4 caracteres de númreros: "))

tx = str(numero)

#u = tx[3]
#d = tx[2]
#c = tx[1]
#m = tx[0]

un = numero // 1 % 10
du = numero // 10 % 10
cu = numero // 100 % 10
mu = numero // 1000 % 10


print(type(tx))
print(f"Unidades: {un}")
print(f"Dezena: {du}")
print(f"Centena: {cu}")
print(f"milhar: {mu}")