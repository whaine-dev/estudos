a = float(input("Digite o valor primeira reta: "))
b = float(input("Digite o valor da segunda reta: "))
c = float(input("Digite o valor da terceira reta: "))

t1 = a + b > c
t2 = a + c > b
t3 = b + c > a

if t1 and t2 and t3:
    print("Forma um triangulo")
else:
    print("Não forma um triangulo")