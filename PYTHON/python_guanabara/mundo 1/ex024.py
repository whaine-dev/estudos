n = input("Digite o nome de sua Cidade: ")

nt = n.title()
nm = nt.split()

sn = nm[0]

if sn == "Santo":
    print(f"A cidade {n} começa com santo")
else:
    print(f"A cidade {n} não começa com Santo")