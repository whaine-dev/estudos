from random import choice

def espaço():
    print("=" * 25)
    print("")

while True:

    jogador = input("Escolha papel, pedra ou tesoura: ")

    ppt = ["papel", "pedra", "tesoura"]

    computador = choice(ppt)

    if computador == jogador:
        print(f"{computador} & {jogador} deu empate!")
        espaço()

    elif computador == ("papel") and  jogador == ("tesoura"):
        print("[PAPEL] VS [TESOURA]") 
        print("o jogador ganhou")

    elif computador == ("tesoura") and jogador == ("papel"): 
        print("[TESOURA] VS [PAPEL]")
        print("a maquina ganhou")
        espaço()

    elif computador == ("papel") and jogador == ("pedra"):
        print("[PAPEL] VS [PEDRA]")
        print("A maquina ganhou")
        espaço()

    elif computador == ("pedra") and jogador == ("papel"):
        print("[PEDRA] VS [PAPEL]")
        print("O jogador ganhou")
        espaço()

    elif computador == ("tesoura") and jogador == ("pedra"):
        print("[TESOURA] VS [PEDRA]")
        print("o jogador ganhou")
        espaço()

    else:
        print("[PEDRA] VS [TESOURA]")
        print("A maquina ganhou")
        espaço()

#O emoji de papeç não pega