from numpy import max, min

n1 = int(input("Digite um número: "))
n2 = int(input("Digite outro número: "))
n3 = int(input("Digite outro número: "))

lista = [n1, n2, n3]
ma = max(lista)
mi = min(lista)

print(f"O maior número: {ma}")
print(f"O menor número: {mi}")