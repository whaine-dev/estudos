d = int(input("Quantos dias o carro ficou alugado?: "))
k = float(input("Quantos Km rodou com o carro?: "))

al = d * 60
km = k * 0.15

r = al + km

print(f"O total a pagar é de R${r}")