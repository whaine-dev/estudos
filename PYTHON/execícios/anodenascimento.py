nome = input('qual o seu nome? ')
ano_de_nascimenro = float(input('qual o seu ano de nascismento? '))
ano_atual= float(input('qual a sua idade atual? ' ))
salario = float(input('qual os eu salário atual: '))
idade = ano_atual - ano_de_nascimenro

print(nome)
print(f'idade: {idade}')
print(f'salário antigo: {salario}')

if idade <= 25:
    print (f'salário novo: {salario + salario * 0.05:.2f}') # 5%

elif idade >= 25:
    print(f'salário novo: {salario + salario * 0.10:.2f}') # 10%

else:
    print
