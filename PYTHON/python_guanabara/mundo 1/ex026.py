f = input("Digite uma frase: ").strip()

#A arara amarela da Amazônia adora andar às margens da água.

qa = f.count("a") + f.count("A")
pa = f.lower().find("a")
ua = f.rfind("a")




print(f"Apareceu a letra (a) {qa} vezes")
print(f"A primeira posição da letra (a) estar na {pa}")
print(f"A ultima posição da letra (a) estar na {ua}")