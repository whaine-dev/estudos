from math import ceil, floor, sqrt 
import emoji

n1 = int(input("digite um número: "))

raiz = sqrt(n1)

print(f"A raiz de {n1} é {ceil(raiz):.2f} arredondada para cima.")
print(f"A raiz de {n1} é {(raiz):.2f} sem arredondamento para cima.")
print(f"A raiz de {n1} é {floor(raiz):.2f} arredondado para baixo")

print(emoji.emojize("eu te amo :red_heart:"))