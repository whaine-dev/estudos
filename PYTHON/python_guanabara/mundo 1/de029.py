n1 = float(input("Digite o km registrado: "))

if n1 > 80:
    limite = (n1 - 80) * 7
    print("você ultrapassou o limite de 80km de velocidade")
    print(f"A multa foi de R${limite}")
else: 
    print("Você estava nos limites estabelecidos")