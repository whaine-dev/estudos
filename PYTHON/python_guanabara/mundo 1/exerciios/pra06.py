from random import shuffle
from time import sleep

n1 = input("Digite o nome do primeiro jogador: ")
n2 = input("Digite o nome do segundo jogador: ")
n3 = input("Digite o nome do terceiro jogador: ")
n4 = input("Digite o nome do quarto jogador: ")
n5 = input("Digite o nome do quinto jogador: ")
n6 = input("Digite o nome do sexto jogador: ")

jogador = [n1, n2 , n3 , n4, n5, n6]

s = shuffle(jogador)

g1 = jogador[0:2]
g2 = jogador[2:4]
g3 = jogador[4:6]

def linha():
    print("=" * 30)



linha()
print("GRUPO - 1")
print("Os sorteados para o time 1 foram....")
sleep(3)
print(g1)
linha()
sleep(1)
print("GRUPO - 2")
print("Os sorteados para o time 2 foram....")
sleep(3)
print(g2)
linha()
print("GRUPO - 3")
print("E os sorteados para o time 3 foram....")
sleep(3)
print(g3)
linha()