4
while True:
    print('\nSEJA BEM VINDO AO SISTEMA DAS 4 OPERAÇÃOES')
    print('escolha uma opcão para realizar a operação desejada: ')
    print('1 - multiplicação')
    print('2 - divisão')
    print('3 - soma')
    print('4 - subtração')
    print('5 - sair')


    opcao = int(input('digite a opção desejada: '))

    if opcao == 1:
        def multiplicacao(numero):
            contador = 1
            print('TABUADA DE MULTIPLICAÇÃO')
            print('-' * 30)

            while contador <= 10:
                print(f'{numero} x {contador} = {numero * contador}')
                contador += 1


        multiplicacao(int(input('digite o número para a tabuada de multiplicação: ')))
        input('\nPressione ENTER para voltar ao menu...')


    elif opcao == 2:
        def divisao(numero):
            contador = 1
            print('\n TABUADA DE DIVISÃO')
            print('-' * 30)

            while contador <= 10:
                print(f'{numero} ÷ {contador} = {numero / contador:.2f}')
                contador += 1
    

        divisao(int(input('digite o número para a tabuada de divisão: ')))
        input('\nPressione ENTER para voltar ao menu...')

    elif opcao == 3:
        def soma(numero):
            contador = 1
            print('\n TABUADA DE SOMA')
            print('-' * 30)

            while contador <=10:
                print(f'{numero} + {contador} = {numero + contador}')
                contador += 1
    

        soma(int(input('digite o número para a tabuada de soma:')))
        input('\nPressione ENTER para voltar ao menu...')

    elif opcao == 4:
        def subtracao(numero):
            contador = 1
            print('\n TABUADA DE SUBTRAÇÃO')
            print('-' * 30)

            while contador <= 10:
                print(f'{numero} - {contador} = {numero - contador}')
                contador += 1

        
        subtracao(int(input('digite o número para a tabuada de subtração:')))
        input('\nPressione ENTER para voltar ao menu...')

    elif opcao == 5:
        print('obrigado por usar o sistema de tabuada, volte sempre!')
        break
    else:
        print('opção inválida, por favor escolha uma opção válida!')

