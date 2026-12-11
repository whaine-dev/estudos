"""
Introdução ao try/except
try -> tentar executar o código
except -> ocorreu algum erro ao tentar executar
"""

print(123)
print(456)
#float('abc') #vai gerar um erro, pois não é possível converter a string 'abc' para um número float

numero_s = input('vou dobrar o número que voê digitar:') 

try: #tentar executar o código, se ocorrer um erro, o código dentro do except será executado
    print('STR:', numero_s)
    numero_f = float(numero_s)
    print('FLOAR:', numero_f)
    print(f'o dobro de {numero_s} é {float(numero_f) * 2:.2f}')

except:#se ocorrer um erro, o código dentro do except será executado
    print(' isso não é um número')

"""if numero_s.isdigit():

    numero_f = float(numero_s)
    print(f'o dobro de {numero_s} é {float(numero_f) * 2:.2f}') #vai gerar um erro, pois o número digitado é uma string e não é possível multiplicar uma string por um número inteiro

else:
    print(' isso não é um número')"""