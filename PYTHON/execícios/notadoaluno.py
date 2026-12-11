"""Pergunte ao usuário:

Nome do aluno

Nota 1

Nota 2

Nota 3

Calcule:

Média das três notas

Mostre:

Nome

Média (com 1 casa decimal)

Classifique:

Se média < 5 → Reprovado

Se média >= 5 e < 7 → Recuperação

Se média >= 7 → Aprovado

Extra:

Se média for exatamente 10 → mostrar:"""
 
nome = input('nome do aluno?')
nota_1 = float(input('nota:'))
nota_2 = float(input('nota:'))
nota_3 = float(input('nota:'))

media = (nota_1 + nota_2 + nota_3) / 3

print(f'a média foi {media:.1f}')

if media < 5:
    print('reprovado')

elif media <7:
    print('recuperação')

else:
    print('aprovado')

if media >=10:
    print('ótima pontuação')
    print