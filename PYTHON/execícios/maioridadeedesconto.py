import time

nome = input('Qual o seu nome?')
idade = int(input('Qual a sua idade?'))
vdg = float(input('Qual o valor do ingresso?'))

print ('carregando....')
time.sleep(3)

if idade >=18 and idade <=60:
    print ('parabèns você acabou de ganhar meia entra de 50% na compra de um engrasso!')
    print (f'O valor do ingresso passou a ser de R${vdg} para R${vdg - vdg * 0.50:.2f}')

elif idade >60:
    print ('parabèns você acabou de ganhar meia entra de 30% na compra de um engrasso!')
    print (f'O valor do ingresso passou a ser de R${vdg} para R${vdg - vdg * 0.30:.2f}')

else:
    print(f'valor normal do ingresso R${vdg}')