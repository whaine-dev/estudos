a = int(input("Digite o primeiro valor: "))
b  = int(input("Digite o segundo valor: "))
c = int(input("Digite o terceiro valor: "))

t1 = a + b > c
t2 = a + c > b
t3 = b + c > a

if t1 and t2 and t3:
    if a == b == c:
        print("Formam um triangulo Equilátero: todos os lados iguais")
    elif a == b or a == c or b == c:
        print("Formam um triangulo isósceles: dois lados iguais")
    else:
        print("Formam um tringulo Escaleno: todos os lados são diferentes")
else:
    print("Não formam um triangulo")