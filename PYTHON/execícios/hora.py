hora = int(input('que horas são? '))

hora_1 = hora

if hora_1 >= 0 and hora_1 <=11:
    print('bom dia')

elif hora_1 >= 12 and hora_1 <=17:
    print(' boa tarde')

elif hora_1 >= 18 and hora_1 <=23:
    print('boa noite')
else:
    print(f'{hora_1} não é um horário valido!')





entrada = input('digite um número:')


if entrada.isdigit():
    entrada_int = int(entrada)
    par_impar = entrada_int % 2 == 0
    par_impar_texto = 'ímpar'

    if par_impar:
        par_impar_texto = 'par'

    print(f'o número {entrada_int} é {par_impar_texto}')
    

else:
    print('você não digitou um número inteiro')
    # ímpar