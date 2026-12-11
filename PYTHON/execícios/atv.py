'''1 - Soma de dois números
2 - Subtração de dois números
3 - Multiplicação de dois números
4 - Divisão de dois números
5 - Verificar se o número é par ou ímpar
6 - Calcular média de 3 notas
7 - Sair'''


def linha():
    print('-' * 30)

def voltar_menu():
    input('\nAperte ENTER para voltar ao menu...')

def somar(num1, num2):
    return num1 + num2

def subtrair(num1, num2):
    return num1 - num2 

def multiplicacao(num1, num2):
    return num1 * num2

def divisao(num1 , num2):
    if num2 == 0:
        return 'Erro: divisão por zero não é permitida.'
    return num1 / num2

def impar_ou_par(num):
    if num % 2 == 0:
        return 'par'
    else:
        return 'impar'

def media(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3          



while True:
    linha
    print('\nCENTAL MENU')
    linha()
    print('1 - soma')
    print('2 - subtração')
    print('3 - multiplicação')
    print('4 - divisão')
    print('5 - verificar se o número é par ou ímpar')
    print('6 - calculaer média de 3 notas')
    print('7 - sair')
    linha()

    opcao = int(input('escolha uma das opções desejada: '))

    if opcao == 1:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))

        resultado = somar(n1, n2)
        print(f'O resultado da soma é: {resultado}')
        voltar_menu()

    elif opcao == 2:
        num1 = float(input('digite o número minuendo: '))
        num2 = float(input('digite o número subtraendo: '))

        resultado = subtrair(num1, num2)
        print(f'o resultado da subtração é: {resultado}')
        voltar_menu()
    
    elif opcao == 3:
        num1 = float(input('digite o nùmero multiplicando: '))
        num2 = float(input('digite o nùmero multiplicador: '))


        resultado = multiplicacao(num1, num2)
        print(f'o resultado da multiplicação é: {resultado}')
        voltar_menu()

    elif opcao == 4:
        num1 = float(input('digite o número dividendo: '))
        num2 = float(input('digite o número divisor: '))

        resultado = divisao(num1, num2)
        print(f' o resultado da divisão é: {resultado}')
        voltar_menu()

    elif opcao == 5:
        num = int(input('digite o número para verificar se é par ou impar: '))
        if num % 2 == 0:
            print(f'o número {num} é par')
            voltar_menu()
        else:
            print(f'o número {num} é impar')
            voltar_menu()
            

    elif opcao == 6:
        nota1 = float(input('digite a primeira nota: '))
        nota2 = float(input('digite a segunda nota: '))
        nota3 = float(input('digite a terceira nota: '))
              
        resultado = media(nota1, nota2, nota3)

        if resultado >= 7:
            print(f' o aluno foi aprovado com média {resultado:.2f}')
            voltar_menu()
        elif resultado >= 5:
            print(f'o aluno está de recuperação com média {resultado:.2f}')
            voltar_menu()
    
        else:
            print(f'o aluno foi reprovado com média {resultado:.2f}')
            voltar_menu()   
        
    elif opcao == 7:
        print('saindo do programa...')
        break
    else:
        print('opção inválida, tente novamente.')
        voltar_menu()


