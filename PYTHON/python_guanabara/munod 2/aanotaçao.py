# ============================================================
#              ANOTAÇÕES DE PYTHON - CURSO COMPLETO
# ============================================================


# ============================================================
# 1. PRIMEIRO PROGRAMA
# ============================================================

print("olá, mundo!")       # imprime texto na tela
print("2" + "2")           # concatenação de strings → "22" (não soma!)


# ============================================================
# 2. VARIÁVEIS E TIPOS PRIMITIVOS
# ============================================================

algo = input("digite seu algo: ")
print(f"o tipo primitivo desse valor é {type(algo)}")   # mostra o tipo da variável
print(f"só tem espaços? {algo.isspace()}")               # verifica se só tem espaços
print(f"é um número? {algo.isnumeric()}")                # verifica se é numérico
print(f"é alfabético? {algo.isalpha()}")                 # verifica se é só letras
print(f"é alfanumérico? {algo.isalnum()}")               # verifica se é letras e números
print(f"tem alguma letra maiúscula? {algo.isupper()}")   # verifica maiúsculas
print(f"tem alguma letra minúscula? {algo.islower()}")   # verifica minúsculas
print(f"está capitalizada? {algo.istitle()}")            # verifica se está em título


# ============================================================
# 3. ENTRADA DE DADOS E OPERAÇÕES BÁSICAS
# ============================================================

n1 = int(input("digite um número: "))      # lê inteiro
n2 = int(input("digite outro número: "))   # lê inteiro

r = n1 + n2
print(f"a soma é: {r}")

n3 = float(input("digite um número: "))    # lê decimal
n4 = float(input("digite outro número: ")) # lê decimal

r2 = n3 + n4
print(f"a soma é: {r2}")


# ============================================================
# 4. OPERADORES ARITMÉTICOS
# ============================================================

print(7 + 3 * 9 ** 4)    # respeita a precedência: ** → * → +
print(15 % 6)             # resto da divisão → 3
print(127 ** (1/3))       # raiz cúbica de 127

nome = input("qual o seu nome? ")
print(f"prazer em te conhecer {nome:=^20}!")  # centraliza com "=" preenchendo 20 chars

n1 = int(input("digite um número:"))
n2 = int(input("digite outro número: "))

a  = n1 + n2      # soma
s  = n1 - n2      # subtração
m  = n1 * n2      # multiplicação
di = n1 // n2     # divisão inteira
d  = n1 / n2      # divisão
ex = n1 ** n2     # potência
rd = n1 % n2      # resto da divisão

print(f"soma: {a}")
print(f"subtração: {s}")
print(f"multiplicação: {m}")
print(f"divisão inteira: {di}")
print(f"divisão: {d:.2f}")       # :.2f → 2 casas decimais
print(f"potência: {ex}")
print(f"resto da divisão: {rd}")


# ============================================================
# 5. STRINGS — FATIAMENTO, ANÁLISE, TRANSFORMAÇÃO E DIVISÃO
# ============================================================

frase = "Curso em Vídeo Python"

# Fatiamento
print(frase)              # imprime a frase completa
print(frase[9])           # pega o caractere na posição 9
print(frase[9:14])        # pega do índice 9 até 13
print(frase[0:21:2])      # pega de 0 a 20 pulando de 2 em 2
print(frase[15:])         # pega do índice 15 até o final
print(frase[:15])         # pega do início até o índice 14
print(frase[9::2])        # pega do índice 9 até o final pulando de 2 em 2
print("")

# Análise
print(len(frase))                # mostra o tamanho da frase
print(frase.count("o"))          # conta quantas vezes aparece "o"
print(frase.count("o", 0, 13))  # conta "o" do índice 0 ao 12
print(frase.find("Vídeo"))       # mostra onde começa a palavra "Vídeo"
print(frase.find("carro"))       # retorna -1 (não existe na frase)
print("Curso" in frase)          # verifica se existe "Curso" → True
print("curdo" in frase)          # verifica se existe "curdo" → False
print("")

# Transformação
print(frase.replace("Python", "Android"))  # substitui Python por Android
print(frase.upper())       # tudo em maiúsculo
print(frase.lower())       # tudo em minúsculo
print(frase.capitalize())  # primeira letra maiúscula
print(frase.title())       # primeira letra de cada palavra maiúscula
print("")

# Divisão
frase2 = "   Aprenda Python  "

print(frase2)              # frase com espaços
print(frase2.strip())      # remove espaços dos dois lados
print(frase2.rstrip())     # remove espaços da direita
print(frase2.lstrip())     # remove espaços da esquerda
print(frase.split())       # separa a frase em uma lista de palavras
print("")

# Junção
palavras = frase.split()       # transforma a frase em lista de palavras
print("-".join(palavras))      # junta as palavras com hífen → Curso-em-Vídeo-Python


# ============================================================
# 6. MANIPULAÇÃO DE STRINGS — EXERCÍCIOS PRÁTICOS
# ============================================================

# --- Nome completo ---
nome = input("digite seu nome completo: ").strip()

ma = nome.upper()               # nome em maiúsculas
mi = nome.lower()               # nome em minúsculas
sm = len(nome.replace(" ", "")) # total de letras sem espaços
pr = nome.split()               # separa as palavras em lista
lt = len(pr[0])                 # quantidade de letras do primeiro nome

print(f"Nome com letras Maiusculas: {ma}")
print(f"Nome com letras minúsculas: {mi}")
print(f"O seu nome tem {sm} caracteres")
print(f"Seu primeiro nome tem {lt} caracteres")

# --- Verificar sobrenome Silva ---
n = input("Digite seu nome: ").lower().title()

ns = "Silva" in n   # True se "Silva" estiver no nome

if ns == True:
    print("Seu nome contém Silva")
else:
    print("Seu nome não contém Silva")

# --- Verificar cidade começando com "Santo" ---
n = input("Digite o nome de sua Cidade: ")

nt = n.title()       # capitaliza o nome da cidade
nm = nt.split()      # separa em palavras
sn = nm[0]           # pega a primeira palavra

if sn == "Santo":
    print(f"A cidade {n} começa com Santo")
else:
    print(f"A cidade {n} não começa com Santo")

# --- Contar letra "a" em uma frase ---
f = input("Digite uma frase: ").strip()

qa = f.count("a") + f.count("A")   # conta "a" maiúsculo e minúsculo
pa = f.lower().find("a")            # posição da primeira ocorrência de "a"
ua = f.rfind("a")                   # posição da última ocorrência de "a"

print(f"Apareceu a letra (a) {qa} vezes")
print(f"A primeira posição da letra (a) está na {pa}")
print(f"A última posição da letra (a) está na {ua}")

# --- Primeiro e último nome ---
n = input("Digite seu nome: ")

nl = n.split()   # separa o nome em lista
pn = nl[0]       # primeiro nome
un = nl[-1]      # último nome (índice -1 pega o último)

print(f"nome completo: {n}")
print(f"primeiro nome: {pn}")
print(f"último nome: {un}")


# ============================================================
# 7. SEPARANDO DÍGITOS DE UM NÚMERO COM ARITMÉTICA
# ============================================================

numero = int(input("Digite 4 caracteres de números: "))

un = numero // 1    % 10   # unidade
du = numero // 10   % 10   # dezena
cu = numero // 100  % 10   # centena
mu = numero // 1000 % 10   # milhar

print(f"Unidades: {un}")
print(f"Dezena: {du}")
print(f"Centena: {cu}")
print(f"Milhar: {mu}")


# ============================================================
# 8. BIBLIOTECA MATH
# ============================================================

import math

# --- Parte inteira (floor) ---
n1 = float(input("Digite um número quebrado: "))
i = math.floor(n1)                  # arredonda para baixo (parte inteira)
print(f"O valor inteiro de {n1} é {i}")

# --- Raiz quadrada e potência ---
from math import ceil, floor, sqrt

n1 = int(input("digite um número: "))
raiz = sqrt(n1)

print(f"A raiz de {n1} é {ceil(raiz):.2f} arredondada para cima.")
print(f"A raiz de {n1} é {raiz:.2f} sem arredondamento.")
print(f"A raiz de {n1} é {floor(raiz):.2f} arredondado para baixo.")

# --- Hipotenusa (Teorema de Pitágoras) ---
print("fórmula: a² = b² + c²")

c1 = float(input("Digite o valor do cateto 1: "))
c2 = float(input("Digite o valor do cateto 2: "))

ca   = math.pow(c1, 2)    # cateto 1 ao quadrado
co   = math.pow(c2, 2)    # cateto 2 ao quadrado
c    = ca + co
raiz = math.sqrt(c)       # raiz quadrada da soma
hi   = math.hypot(c1, c2) # calcula a hipotenusa diretamente

print(f"x² = {ca} + {co}")
print(f"x² = {c}")
print(f"x = {raiz:.2f}")
print(f"Valor da hipotenusa: {hi:.2f}")

# --- Funções trigonométricas ---
from math import cos, sin, tan, radians

n1 = float(input("Digite o ângulo para descobrir seno, cosseno e tangente: "))

a = radians(n1)   # converte graus para radianos

s = sin(a)   # seno
c = cos(a)   # cosseno
t = tan(a)   # tangente

print(f"valor de {n1}° em sen é: {s:.2f}")
print(f"valor de {n1}° em cos é: {c:.2f}")
print(f"valor de {n1}° em tan é: {t:.2f}")


# ============================================================
# 9. CONDICIONAIS (if / elif / else)
# ============================================================

# --- Aprovado ou reprovado ---
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))

m = (n1 + n2) / 2

if m >= 7:
    print(f"Sua média foi: {m}")
    print("Aprovado")
else:
    print(f"Sua média foi: {m}")
    print("Reprovado")

# --- Par ou ímpar ---
n1 = int(input("Digite um número: "))

if n1 % 2 == 0:
    print("par")
else:
    print("ímpar")

# --- Conversor de medidas ---
c = int(input("Digite a opção de conversão para Metros: "))

print("1 - centímetros")
print("2 - milímetros")

if c == 1:
    m1 = float(input("Digite o valor em M para converter em cm: "))
    cm = m1 * 100
    print(f"Valor em cm: {cm}")
elif c == 2:
    m2 = float(input("Digite o valor em M para converter em mm: "))
    mm = m2 * 1000
    print(f"Valor em mm: {mm}")
else:
    print("Opção digitada não existe, tente novamente!")

# --- Conversor de temperatura (Celsius → Fahrenheit) ---
c = float(input("Informe a temperatura em °C: "))

t = (c * 9 / 5) + 32
print(f"A temperatura em Fahrenheit é: {t}°F")

# --- Conversor de moeda ---
c = float(input("Digite o valor em reais para converter em dólar: "))

d = c / 5.08
print(f"Com R${c} você pode comprar {d:.2f} dólares")

# --- Multa por velocidade ---
n1 = float(input("Digite o km/h registrado: "))

if n1 > 80:
    limite = (n1 - 80) * 7
    print("Você ultrapassou o limite de 80 km/h")
    print(f"A multa foi de R${limite}")
else:
    print("Você estava dentro dos limites estabelecidos")

# --- Preço de viagem por distância ---
dm = float(input("Digite a distância da viagem: "))

if dm <= 200:
    valor1 = dm * 0.50
    print(f"Valor da viagem: R${valor1}")
else:
    valor2 = dm * 0.45
    print(f"Valor da viagem longa: R${valor2}")

# --- Ano bissexto ---
from datetime import date

ano = int(input("Descubra se o ano é bissexto: "))

if ano == 0:
    ano = date.today().year   # usa o ano atual se digitar 0

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f"O ano {ano} é bissexto!")
else:
    print(f"O ano {ano} não é bissexto.")

# --- Maior e menor entre três números ---
from numpy import max, min

n1 = int(input("Digite um número: "))
n2 = int(input("Digite outro número: "))
n3 = int(input("Digite outro número: "))

lista = [n1, n2, n3]
ma = max(lista)   # maior valor
mi = min(lista)   # menor valor

print(f"O maior número: {ma}")
print(f"O menor número: {mi}")

# --- Aumento de salário por faixa ---
salario = float(input("Digite o valor do seu salário: "))

dez_salario    = salario + (salario * 0.10)   # aumento de 10%
quinze_salario = salario + (salario * 0.15)   # aumento de 15%

if salario > 1250:
    print(f"Seu salário passou a ser R${dez_salario:.2f} com aumento de 10%")
else:
    print(f"Seu salário passou a ser R${quinze_salario:.2f} com aumento de 15%")

# --- Verificar se forma um triângulo ---
a = float(input("Digite o valor da primeira reta: "))
b = float(input("Digite o valor da segunda reta: "))
c = float(input("Digite o valor da terceira reta: "))

t1 = a + b > c   # condição 1
t2 = a + c > b   # condição 2
t3 = b + c > a   # condição 3

if t1 and t2 and t3:
    print("Forma um triângulo")
else:
    print("Não forma um triângulo")


# ============================================================
# 10. EXERCÍCIOS DE CÁLCULO
# ============================================================

# --- Antecessor e sucessor ---
n1 = int(input("Digite um valor para saber seu antecessor e sucessor: "))

a = n1 - 1   # antecessor
s = n1 + 1   # sucessor

print(f"Antecessor: {a}")
print(f"Valor original: {n1}")
print(f"Sucessor: {s}")

# --- Dobro, triplo e raiz ---
n2 = int(input("Digite qualquer valor: "))

d = n2 * 2          # dobro
t = n2 * 3          # triplo
r = n2 ** (1/2)     # raiz quadrada

print(f"Original: {n2}, \nDobro: {d}, \nTriplo: {t}, \nRaiz: {r:.2f}")

# --- Média de notas ---
n1 = float(input("Digite a primeira nota do aluno: "))
n2 = float(input("Digite a segunda nota do aluno: "))

r = (n1 + n2) / 2
print(f"A média do aluno é: {r}")

# --- Área da parede e quantidade de tinta ---
n1 = float(input("Digite o valor da altura: "))
n2 = float(input("Digite o valor da largura: "))

area  = n1 * n2      # área total da parede
tinta = area / 2     # estimativa de litros de tinta

print(f"A área da parede é: {area}m²")
print("Consultar no manual da tinta quantos litros pintam 1m².")

# --- Desconto de 5% ---
p = float(input("Digite o valor do produto: "))

d = p - (p * 0.05)
print(f"O valor do produto com 5% de desconto: R${d:.2f}")

# --- Aumento de salário de 15% ---
s = float(input("Digite o valor do seu salário: "))

a = s + (s * 0.15)
print(f"Com 15% de aumento seu salário vai passar a ser: R${a:.2f}")

# --- Custo de aluguel de carro ---
d = int(input("Quantos dias o carro ficou alugado? "))
k = float(input("Quantos km rodou com o carro? "))

al = d * 60       # diária × dias
km = k * 0.15     # custo por km rodado
r  = al + km      # total

print(f"O total a pagar é de R${r:.2f}")


# ============================================================
# 11. RANDOM — NÚMEROS E ESCOLHAS ALEATÓRIAS
# ============================================================

import random
import time

# --- Sorteio de aluno ---
print("Sorteio para apagar o quadro")

a1 = input("Digite o nome do aluno 1°: ")
a2 = input("Digite o nome do aluno 2°: ")
a3 = input("Digite o nome do aluno 3°: ")
a4 = input("Digite o nome do aluno 4°: ")

alunos   = [a1, a2, a3, a4]
escolhido = random.choice(alunos)   # escolhe aleatoriamente da lista

print("carregando...")
time.sleep(3)   # aguarda 3 segundos
print(f"O aluno escolhido foi: {escolhido}")

# --- Jogo de adivinhação ---
from random import choice

while True:
    n1 = int(input("Adivinhe um número de 1 a 5: "))

    lista = list(range(1, 6))   # [1, 2, 3, 4, 5]
    s     = choice(lista)       # sorteia um número da lista

    if s == n1:
        print("Parabéns, você acertou!")
        break                   # sai do loop quando acertar
    else:
        print("Que pena, não foi dessa vez!")


# ============================================================
# 12. CORES NO TERMINAL (ANSI)
# ============================================================

print("\033[1;36;30m oi, tudo bem?\033[m")
# \033[  → inicia o código de cor
# 1      → negrito
# 36     → cor do texto (ciano)
# 30     → cor de fundo (preto)
# \033[m → reseta as cores