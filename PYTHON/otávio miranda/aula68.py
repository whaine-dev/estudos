while True:
    numero_1 = input('digite um número: ')
    numero_2 = input('digite outro número: ')
    operador = input('digite o operador (+, -, *, /): ')

    numeros_validos = None


    try:
        num_1_float = float(numero_1)
        num_2_float = float(numero_2)
        numeros_validos
    except:
        numeros_validos = None
        print('error')

        if numeros_validos is None:
            print('um ou ambos os números digiado são invalidos')
            continue

        operadores_permitidos = '+, -, *, /'

        if operador not in operadores_permitidos:
            print('operador inválido')
            continue

        if len(operador) > 1:
            print('digite apenas um operador')
            continue
        
        print('realizando sua conta. confira o resultado abaixo')
        if operador == '+':
            print(f'{num_1_float} + {num_2_float}=', num_1_float + num_2_float)
        
        elif operador == '-':
            print(f'{num_1_float} - {num_2_float}=', num_1_float - num_2_float)

        elif operador == '/':
            print(f'{num_1_float} / {num_2_float}=', num_1_float / num_2_float)

        elif operador == '*':
            print(f'{num_1_float} * {num_2_float}=', num_1_float * num_2_float)

        else:
            print('nunca deveria chegar aqui')

        sair = input('Quer sair?  [s]im:').lower().startswith('s')

    

        if sair is True:
            print('Saindo...')
            break