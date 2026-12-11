t = int(input("Digite uma tabuada de multipliçao: "))

n = 0
for i in range(1, 11):
    n = t * i
    print(f"{t} x {i} = {n}")