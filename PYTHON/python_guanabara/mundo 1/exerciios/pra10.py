from random import choice
from time import sleep

def espaço():
    print("")
    print("=" * 25)
    



while True:
    frutas = ["🍇", "🍉", "🍌", "🍓", "🍑"]

    f1 = choice(frutas)
    f2 = choice(frutas)
    f3 = choice(frutas)


    input("Aperte [ENTER] para iniciar o jogo 🎰")
    print("Girando...")
    sleep(1)
    espaço()

    if f1 == f2 == f3:
        print(f"Jackpot! {f1} | {f2} | {f3}")
        espaço()
        break

    elif f1 == f2:
        print(f"Quase lá! {f1} | {f2} | {f3}")
        espaço()

    elif f1 == f3:
        print(f"Quase lá! {f1} | {f2} | {f3}")
        espaço()
    
    elif f2 == f3:
        print(f"Quase lá! {f1} | {f2} | {f3}")
        espaço()

    else:
        print(f"tente de novo! {f1} | {f2} | {f3}")
        espaço()



