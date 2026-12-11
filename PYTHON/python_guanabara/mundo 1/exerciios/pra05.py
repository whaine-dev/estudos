from random import choice
from numpy import max, min

dado = [1, 2, 3, 4, 5, 6]

u = choice(dado)
d = choice(dado)
t = choice(dado)
q = choice(dado)
c = choice(dado)

ma_v = max([u, d, t, q, c])
me_v = min([u, d, t, q, c])

print(f"número do dado: {u}")
print(f"número do dado: {d}")
print(f"número do dado: {t}")
print(f"número do dado: {q}")
print(f"número do dado: {c}")
print(f"maior valor {ma_v}")
print(f"menor valor: {me_v}")