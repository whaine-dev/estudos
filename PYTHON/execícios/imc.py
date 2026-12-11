nome = input('qual o seu nome?')
idade = input('qual a sua idade?')
altura = float(input('qual a sua altura?'))
peso = float(input('qual o seu peso?'))
imc = float (peso / altura ** 2)

print(nome)
print(idade)
print(f'IMC: {imc:.1f}')



if imc < 18.5:
    print('peso baixo')
    
elif imc < 25:
     print('peso normal')

elif imc < 30:
     print('peso em excesso')

elif imc < 40:
     print('obesidade')

else:
     print('obesidade extrema')







''' peso baixo = <18,50 
    peso normal = 18.50 - 24,90
    peso em excesso = 25-29.90 
    obesidade = >30
    obesidade extrema = 35>'''

