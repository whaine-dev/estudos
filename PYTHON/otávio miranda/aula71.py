frase = 'o python é uma linguagem de programação'\
        ' multiparadigma'\
        'python foi criado por guido van rossum'.lower()

print(frase.count('é'))
print(frase)



print('iterações com while')

i= 0 

apareeu_mais_vezes = 0
qtd_apareceu_mais_vezes = ''

while i < len(frase):
    letra_atual = frase[i]

    if letra_atual == ' ':
        i += 1
        continue

    quantas_vezes_letras_apareceu = frase.count(letra_atual)

    if quantas_vezes_letras_apareceu > apareeu_mais_vezes:
        apareeu_mais_vezes = quantas_vezes_letras_apareceu
        qtd_apareceu_mais_vezes = letra_atual

    i += 1

print('a letra que apareceu mais vezes foi'
      f' {qtd_apareceu_mais_vezes} que apareceu '
      f'{apareeu_mais_vezes}x')