def linha():
    print('-' * 30)

def saudacao(nome):
    print(f'olá {nome}')

nome = input('digite seu nome: ')
    


linha()
saudacao(nome)
linha()

def dobro(numero):
    print(numero * 2)


print('digite um valor e ele será multiplicado por 2')
numero = int(input('digite qualquer valor: '))

linha()
dobro(numero)
linha()


def verificar_idade(idade): 
    if idade >= 18:
        print('maior de idade')
    else:
        print('menor de idade: ')
    
idade = int(input('digite sua idade:'))


linha()
verificar_idade(idade)
linha()

def aprovado(nota1, nota2, nota3):
    nota_final = (nota1 + nota2 + nota3) / 3

    if nota_final >= 7:
        print(f'nota do aluno foi {nota_final:.2f}:aprovado')
    else:
        print(f'nota do aluno foi {nota_final:.2f}: reprovado')


nota1 = float(input('digite a nota do aluno: '))
nota2 = float(input('digite a nota do aluno: '))
nota3 = float(input('digite a nota do aluno: '))

linha()
aprovado(nota1, nota2, nota3)
linha()


def login(usuario, login):
    if usuario == 'abc' and login == '123':
        print('login correto')
    else:
        print('login incorreto')


usuario_d = input('digite seu usuario: ').strip()
login_d = input('digite seu login: ').strip()

linha()
login(usuario_d, login_d)
linha()

def saque(saldo, valor):
    

    if saldo >= valor:
        print('saque realizado')
    else:
        print('saldo infuficiente')


saldo =  float(input('digite seu saldo: '))
valor = float(input('digite o valo do saque: '))

linha()
saque(saldo, valor)
linha()




