import math

ca = float(input("Cateto adjagente: "))
co = float(input("Cateto oposto: "))

c1 = math.pow(ca, 2)
c2 = math.pow(co, 2)

raiz = math.sqrt(c1 + c2)

ang = math.degrees(math.atan(co / ca))
ang1 = 90 - ang
ang2 = ang + ang1 + 90


print(f"hipotenusa: {raiz:.2f}")
print(f"resultafo das soma dos angulo: {ang2}")

