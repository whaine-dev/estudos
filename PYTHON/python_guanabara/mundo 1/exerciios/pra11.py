from random import choice, randint

while True:
    
    input("Aperte [ENTER] para iniciar o Quiz: ")

    op = ["+", "-", "x"]

    sn1 = randint(1, 101)
    sn2 = randint(1, 101)
    op = choice(op)

    print(f"resolva: {sn1} {op} {sn2}")

    if op == "+":
        a = sn1 + sn2
        r1 = float(input("Digite o resultado: "))

        if a == r1:
            print("acertou: 🎖️")

    elif op == ("-"):
        s = sn1 - sn2
        r2 =float(input("Digite o resultado: "))

        if s == r2:
            print("acertou: 🎖️")

    elif op == "*":
        m = sn1 * sn2
        m2 =float(input("Digite o resultado: "))

        if m == m2:
            print("acertou: 🎖️")


    


    
    