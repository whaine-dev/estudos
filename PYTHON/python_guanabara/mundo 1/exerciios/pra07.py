from random import choice
from time import sleep

def espaço():
    print("")
    

while True:
    n1 = int(input("Escolha um número de 1 a 100: "))
    print("carregando...")
    espaço()
    sleep(0.50)
    s = list(range(1, 101))

    sorteio = choice(s)

    if sorteio == n1:
        print(f"Parabéns! o número {n1} foi sorteado.")
        print(f"número sorteado: {sorteio}")
        espaço()
        break
    elif sorteio < n1:
        print(f"O número {n1} é maior que 100.")
        print("tente novamente")
        espaço()
    else:
        print(f"número sorteado: {sorteio}")
        print(f"Que pena, o seu número: {n1} não foi sorteado.")
        print("tente novamente")
        espaço()