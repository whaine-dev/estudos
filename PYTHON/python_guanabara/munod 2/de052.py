n = int(input("Digite um número: "))

for i in range(1, n, + 1):
    if n % i == 0:
        print("\033[32m", end=" ")
    else:
        print("\033[31m", end=" ")
        
print(i, end=" ")