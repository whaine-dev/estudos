nome =input('qual o seu nome?')
salario = float(input('qual o seu salário?'))
novo_salario = salario + (salario / 100 * 10)

print(nome)
print(f'Seu salário antigo: {salario}')
print(f'Seu salário novo agora é {novo_salario}')

if salario <2000:
    print('salário baixo')

elif salario <5000:
    print('salário médio')

else:
    print('salário alto')