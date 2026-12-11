from random import choice

while True:
    n1 = int(input("Adivinhe um número de 1 a 5: "))

    lista = list(range(1, 6))

    s = choice(lista)

    if s == n1:
        print("parabêns, você acretou")
        break
    else:
        print("Que pena, não foi dessa vez!")