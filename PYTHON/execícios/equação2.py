import math
import time

def linha():
    linha = "=" * 30
    print(linha)

linha()

print("△ = b2 - 4.a . c")

bD = int(input("digite quem é b: "))
aD = int(input("digite quem é a: "))
cD = int(input("digite quem é o c: "))

elevadoD = bD ** 2 
vezes_quatro = aD * 4 * cD
resultadoD = elevadoD - vezes_quatro

print("carregando...")

linha()

time.sleep(1.25)

print(f"Δ = {elevadoD} - 4 . {aD} . {cD}")
print(f"Δ = {elevadoD} - {vezes_quatro}")
print(f"Δ = {resultadoD} ") 

if resultadoD < 0:
    print("carregando...")
    time.sleep(1.25)
    print("não exitem raízes reais.")

else:
    print("carregando...")
    time.sleep(1.25)

    linha()

    print("X = -b ± √Δ / 2.a")

    print(f"-{bD} ± √{resultadoD} / 2 . {aD}")

    a2 = aD * 2

    raiz = math.sqrt(resultadoD)

    rx1 = - bD + raiz
    rrx1 = rx1 / a2

    linha()

    print(f"x1: -{bD} + {raiz:.2f} / {a2}")
    print(f"x1: {rx1:.2f} / {a2}")
    print(f"resultado de x1: {rrx1:.2f}")

    linha()

    rx2 = - bD - raiz
    rrx2 = rx2 / a2

    print(f"x2: -{bD} - {raiz:.2f} / {a2}")
    print(f"x2: {rx2:.2} / {a2}")
    print(f"resultado de x2: {rrx2:.2f}")

    linha()







