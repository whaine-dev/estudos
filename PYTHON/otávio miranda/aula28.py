"""
Exercício
Peça ao usuário para digitar seu nome
Peça ao usuário para digitar sua idade
Se nome e idade forem digitados:
    Exiba:
        Seu nome é {nome}
        Seu nome invertido é {nome invertido}
        Seu nome contém (ou não) espaços
        Seu nome tem {n} letras
        A primeira letra do seu nome é {letra}
        A última letra do seu nome é {letra}
Se nada for digitado em nome ou idade: 
    exiba "Desculpe, você deixou campos vazios."
"""

import time

for tentativas in range(3):

     nome = input('Qual é o seu nome? ').strip()
     idade = input('Qual sua idade? ').strip()
     print('carregando...')
     time.sleep(1)

     if nome and idade:
        print(f'seu nome é {nome} e sua idade é {idade}')
        print(f'seu nome invertido é {nome [::-1]} e a sua idade invertida é {idade[::-1]}')
        if " " in nome:
            print('Seu nome contém espaços')
        else:
            print('Seu nome não contém espaços')
        print(f'seu nome tem {len(nome)} letras')
        print(f'aprimeira letra do seu nome é {nome[0]}')
        print(f'a ultima letra do seu nome é {nome[-1]}')
        break
else:
     if tentativas == 2:
         print(f'você tem apenas {2 - tentativas} tentativas restantes')
         print('Desculpe, mas você deixou campos vazios. Por favor, preencha o seu nome e idade novamente.')
   


