'''Exercício 1: Cálculo de Bônus de Vendas (RH/Vendas): uma empresa decidiu dar um bônus de 10% 
sobre o faturamento total para a equipe de vendas. Calcule o valor do bônus e o faturamento 
final da empresa após subtrair esse bônus.

Faturamento inicial: 50.000
Percentual de bônus: 0.10'''

# faturamento = 50000
fat = float(input("digite o faturamneto total da empresa: "))

# exemplo: 10% = 0.10, 20% = 0.20, 30% = 0.30, etc.
bonus = float(input("digite o porcentual de bônus (em decimal): "))

#bonus de 10% sobre o faturamento total
bonus_f = fat * bonus

#faturamento final da empresa após subtrair o bônus

faturamento_f = fat - bonus_f

print(f"o valor do bônus é: {bonus_f}")
print(f"faturamento final da empresa após subtrair o bônus é: {faturamento_f}")



