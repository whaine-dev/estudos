while True:
    sair = input('Quer sair?  [s]im:')
    sair = sair.lower().startswith('s')
    
    if sair is True:
        print('Saindo...')
        break
    