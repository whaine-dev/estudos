
while True:
    def linha():
        print('-' * 30)

    def saudacao(nome):
            print(f'olá {nome}')

    def dobro(numero):
         print(numero * 2)


    def verificar_idade(idade): 
            if idade >= 18:
             print('maior de idade')
            else:
                print('menor de idade: ')

    def aprovado(nota1, nota2, nota3):
            nota_final = (nota1 + nota2 + nota3) / 3

            if nota_final >= 7:
                print(f'nota do aluno foi {nota_final:.2f}:aprovado')
            else:
                print(f'nota do aluno foi {nota_final:.2f}: reprovado')

    def login(usuario, senha):
            if usuario == 'abc' and senha == '123':
                print('login correto')
            else:
                print('login incorreto')


    def saque(saldo, valor):
    
            if saldo >= valor:
             saldo_A = saldo - valor
             print(f'saldo atual: {saldo_A:.2f}')
             print('saque realizado')
            else:
                print('saldo insuficiente')

    

    linha()
    print('CENTRAL PYTHON')

    linha()
    print('1 - saudação')
    linha()
    print('2 - dobro')
    linha()
    print('3 verificar idade')
    linha()
    print('4 - aprovação')
    linha()
    print('5 - login')
    linha()
    print('6 - saque')
    linha()
    print('7 - sair')
    linha()

    opcao = int(input('escolha umas das opção desejada:'))


    if opcao == 1: 
        
        nome = input('digite seu nome: ')
        saudacao(nome)
        input('\nPressione ENTER para voltar ao menu...')


    elif opcao == 2:

        print('digite um valor e ele será multiplicado por 2')
        numero = int(input('digite qualquer valor: '))
        dobro(numero)
        input('\nPressione ENTER para voltar ao menu...')


    elif opcao == 3:
        
        idade = int(input('digite sua idade:'))
        verificar_idade(idade)
        input('\nPressione ENTER para voltar ao menu...')

    elif opcao == 4:

        nota1 = float(input('digite a nota do aluno: '))
        nota2 = float(input('digite a nota do aluno: '))
        nota3 = float(input('digite a nota do aluno: '))

        aprovado(nota1, nota2, nota3)
        input('\nPressione ENTER para voltar ao menu...')

    elif opcao == 5:
        

        usuario_d = input('digite seu usuario: ').strip()
        login_d = input('digite seu login: ').strip()
        login(usuario_d, login_d)
        input('\nPressione ENTER para voltar ao menu...')


    elif opcao == 6:

        saldo =  float(input('digite seu saldo: '))
        valor = float(input('digite o valo do saque: '))
        saque(saldo, valor)
        input('\nPressione ENTER para voltar ao menu...')

    elif opcao == 7:
        print('saindo do sistema')
        break
    else:
        print('opção invalida')
        input('\nPressione ENTER para voltar ao menu...')




