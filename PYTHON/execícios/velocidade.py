nome_do_condutor = input('nome do condutor:')
vp = float(input('velocidade permitida:')) #velocidade permitida 80km
vc = float(input('velocodade do carro:'))  #velocidade do carro 90km

exesso = (vc - vp) * 7

if vc - vp:
    exesso = (vc - vp) * 7
    multa = exesso
    print('O condutor estava utrapassando os limites de velocidade.')
    print(f'Multa aplicada de R${multa}')
    print('O condutor estava nos limite de velocidade')

else:
    print('O condutor estava nos limite de velocidade')

