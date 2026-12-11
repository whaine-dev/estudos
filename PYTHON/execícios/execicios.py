import time
from datetime import datetime

hora = datetime.now().hour

if hora < 12:
    saudacao = 'Bom dia'
elif hora < 18:
    saudacao = 'Boa tarde'
else:
    saudacao = 'Boa noite'

nome = input(saudacao + '! qual é os eu nome?')
print('olá ', nome,', em que posso lhe ajudar?')
time.sleep(2)

print('1 - deposito bancario')
print('2 - compra não reconhecida')
print('3 - cartão com defeito')
opcao = input('escolha o número da opção desejada: ')
time.sleep(2)


if opcao == '1':
    print('deposito bancario')
    print('para realizar um depósito, vá até uma agência ou caixa eletrônico')
    print('tenha em mãos os dados da conta e o valor a ser depositado')
    time.sleep(2)

elif opcao == '2':
    print('compra não reconhecida')
    print('Caso não reconheça a compra, entre em contato com o banco')
    print('O cartão pode ser bloqueado para sua segurança')
    time.sleep(2)

elif opcao == '3':
    print('cartão com defeito')
    print('Se o cartão estiver com defeito, faça uma solicitação da segunda via')
    print('O novo cartão será enviado para o seu endereço no prazo de 24h em dias úteis')
    time.sleep(2)

    satisfacao = input('Você ficou satifeito com o atendimento? (sim ou não): ')

    obrigado = input('obrigado pela sua resposta!')