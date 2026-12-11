
"""
Docstring for aula1 
eu escrevo o que eu quiser e posso usar para notas
"""
# permite escrever um comentário
print(15426)
print(12, 38, 343, sep="-" )
print(12, 21, 555, sep= 'ooo')
print('keven whaine')
print("keven whaine")
print('carro,', 'moto')
print(10, 'ano')
print(1.2)
print( type('whaine') ) 
print( type(50) )
print( type(-5.9), type(1.3), type(0.0) )
print( 22 == 22) #sim => True verdadeiro
print( 10 == 15) #não => False falso
print( type (True))
print( type (False))
print( type (50 == 50))
print( type (50 == 30))
print( int('1'), type('1'))
print(int('1') + 1 )
print(float('1.5') + 1 )
print(type(float('1.53') + int(4)))
print('se eu somar a minha primeira nota do primeiro bimestre que é 9.5 e a do sengundo que é 8 vai dar:'), (float('9.5') + int(8))
print(str(10) + ' anos')
nome_completo = 'keven whanine'
soma_cinco_mais_quatro = 2 + 2

print(nome_completo)
print(soma_cinco_mais_quatro, nome_completo)
nome = 'kawan'
idade = 19
maior_de_idade = idade >= 18
print('nome:', nome, 'Idade:', idade)
print('È maior de idade?', maior_de_idade)

adicao = 10 + 45
print('adição', adicao)

subtracao = 20 - 5
print('subtração', subtracao)

multiplicacao = 45 * 5 
print("multiplicação", multiplicacao)

divisao = 24 / 2
print('divisão', divisao) # divição quebrada

divisao_inteira = 30 // 4 # divição inteira
print('divisão inderira', divisao_inteira)

exponenciacao = 3 ** 45 # elevando
print('exponenciação', exponenciacao)

modulo = 83 % 2
print('módulo', modulo) # resto da divição

concatenacao = 'keven' + ' ' + 'mayara'
print('concatenação', concatenacao)

a_15_vezes = 'k' * 15
cinco_veses_whaine = 'whaine' * 5
print(a_15_vezes)
print(cinco_veses_whaine)

conta_1 = (1 + 6) ** (8 + 5)
print(conta_1) 

conta_2 = (1 + int(0.8 * 0.5)) ** (8 + 5)
print(conta_2)

nome ='whaine'
altura = 1.89
peso = 67.5
imc = peso / (altura * altura)

print('imc:', peso /(altura * altura) )

faturamento = 50000
bonus = 0.10
bonus_total = faturamento * bonus
faturamento_liquido = faturamento - bonus_total
print('faturamento_liquido', faturamento)
print('bonus total', bonus_total)

nome = 'whaine'
sobrenome = 'silva'

nome_completo = nome + ' ' + sobrenome
print(nome_completo)

numero = 27

print(numero % 2 == 0 )
print(numero % 3 == 0 )
print(numero % 5 == 0 )

texto = 'python'
print(texto[0])
print(texto [5])
print(texto * 3 )

largura = 5
altura1 = 10

perimetro = largura * 2 + altura1 * 2
area = largura * altura1

print(area)
print(perimetro)

nome = 'whaine'
altura = 1.84
peso = 95.2
imc = peso / altura ** 2
linha1 = f'{nome} tem {altura:23f} de altura'
linha2 = f'peso {peso} quilos e seu imc é'
linha3 = f'{imc:.2f}'

nome_1 = 'whaine'
altura_1 = 18944.44
peso_1 = 67.5
imc_1 = altura_1 * 2 / peso_1

linha1 = (f'{nome_1}, tem {altura_1:,.4f} de altuea' )
linha2 = (f'{peso} de peso quilos e seu imc é')
linha3 = (f'{imc:.1f}')

print(linha1)
print(linha2)
print(linha3)

a = 'A'
b = 'B'
c = 1.1
d = 22 * 8
string = 'a={parametro1}  b={parametro2} c={parametro3} d={parametro3}'

formato = string.format(parametro1=a, parametro2=b, parametro3=c, parametro4=d)

print(formato)


nome_ = input('qual seu nome?')
print(f'o seu nome é {nome}')

idade1 = input('digite sua idade.')
print(f'o número é {idade1}')

numero_1 = (input('digite um número'))
numero_2 = (input('digite outro número'))

int_numero1 = int(numero_1)
int_numrto2 = int(numero_2)

print(f'A soma dos números é: {int_numero1 + int_numrto2}')