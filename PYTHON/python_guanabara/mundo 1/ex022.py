nome = input("digite seu nome completo: ").strip()

ma = nome.upper()
mi = nome.lower()
sm = len(nome.replace(" ", ""))
pr = nome.split()
lt = len(pr[0])



print(f"Nome com letras Maiusculas: {ma}")
print(f"Nomes com letras minuscula: {mi}")
print(f"O seu nome tem {sm} caracteres")
print(f"seu primriro nome tem {lt} caracteres")