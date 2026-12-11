def linha():
    print('-' * 30)

def par_ou_impar(numero):
    if numero % 2 == 0:
        print('número par')
    else:
        print('número impar')

def idade(idade):
    if idade >= 18:
        print('maior de idade')
    else:
        print('manor de idade')

def aprovado(nota):
    if nota >= 7:
        print('aprovado')
    else:
        print('reprovado')

def login(usuario, senha):
    if usuario == 'admin' and senha == 123:
        print('login correto')
    else:
        print('login incorreto')


def saque(saldo, valor):
    if saldo >= valor:
        print('saque realizado')
    else:
        print('saldo insuficiente')





linha()
par_ou_impar(22)
par_ou_impar(75)
linha()
idade(18)
idade(16)
linha()
aprovado(8)
aprovado(4)
linha()
login('admin', 123)
login('admin', 23)
linha()
saque(500, 20)
saque(50, 200)
linha()