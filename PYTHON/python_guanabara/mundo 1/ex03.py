def linha():
    print("=" * 30)

n1 = int(input("Digite um valor para saber os eu antecessor e seu sucessor: "))

a = n1 - 1
s = n1 + 1

print(f"antecessor: {a}")
print(f"valor original: {n1}")
print(f"sucessor: {s}")

linha()

n2 = int(input("Digite qualquer valor: "))

d = n2 * 2
t = n2 * 3
r = n2 ** 2

print(f"original: {n2}, \ndobro: {d}, \ntripo: {t}, \nraiz: {r}")

linha()

c = input("digite em qual a opção você que converter em Metros")

print("1 - centimetros")
print("2 - milímetros")

if c == 1:
    m1 = float(input("digite o valor em M para converter em cm: "))
    cm = m1 * 10
    print(f"valor cm: {cm}")

elif c == 2:
    m2 = float(input("digite o valor em M para converter em mm: "))
    mm = m2 * 100
    print(f"valor em mm {mm}")