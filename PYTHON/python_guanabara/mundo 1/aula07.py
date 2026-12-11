print(7+3*9**4)
print(15%6)
print(127**(1/3))
nome = input("qual o seu nome? ")
print(f"prazer em te conhecer {nome:=^20}!")

n1 = int(input("digite um número:"))
n2 = int(input("digite outro número: "))

a = n1 + n2
s = n1 - n2
m = n1 * n2
di = n1 // n2
d = n1 / n2
ex = n1 ** n2
rd = n1 % n2

print(f"soma: {a}")
print(f"subtração: {s}")
print(f"multiplicação {m}")
print(f"divisão inteira: {di}")
print(f"divisão: {d:.2f}")
print(f"potencia: {ex}")
print(f"resto da divisão: {rd}")
