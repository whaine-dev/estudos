print("Escolha uma das opção")

print("1 - Binário")
print("2 - Octal")
print("3 - Hexadecimal")

s = int(input("Digite algum número inteiro: "))


if s == 1 or s == "Binário":

    n1 = int(input("Escolha o número para converter em Binário: "))

    bi = bin(n1)

    print(f"\033[0;32mValor em Binário: {bi}\033[m")
elif s == 2 or s == "Octal":

    n2 = int(input("Escolha o número para converter em Octal: "))
    
    ot = oct(n2)

    print(f"\033[0;32mO valor em Octal: {ot}\033[m")

elif s == 3 or s == "Hexadecimal":

    n3 = int(input("Escolha o número para converter em Hexadecimal: "))

    he = hex(n3)

    print(f"\033[0;32mO valor em Hexadecimal: {he}\033[m")



else:
    print("\033[0;31mEssa opção não existe\033[m")


