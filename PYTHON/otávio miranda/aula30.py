from datetime import datetime
data_atual = datetime.now()

velocidade = 120 #velocidade atual do carro
local_carro = 100  #local em que o carro está na estrada
placa_do_carro = "AGE-1K234"
proprietário_do_carro = 'keven whaines'

RADAR_1 = 60 # velocidade atual do carro
LOCAL_1 = 100 # local em que o carro està na estrada
RADAR_RANGE = 1 # A distancia onde o radar oega

velocidade_caroo_passou_do_radar_1 = velocidade > RADAR_1 

carro_multado_radar_1 = local_carro >= (LOCAL_1 - RADAR_RANGE) and \
    local_carro <= (LOCAL_1 + RADAR_RANGE) and \
        velocidade > RADAR_1

velocidade_considerada = velocidade - 7


if velocidade_caroo_passou_do_radar_1:
    print(id('carro passou do limite de velocidade do radar 1'))

    if carro_multado_radar_1 and velocidade_caroo_passou_do_radar_1: 
        print('carro multado em radar1')
        if velocidade_considerada > RADAR_1:

            if  velocidade_considerada <= RADAR_1 * 1.20: 
                print(f'{placa_do_carro}')
                print(f'{proprietário_do_carro}')
                print(data_atual)
                print('multa leve')
                print('valor da multa: R$130,16')
                print('pontuação: 4 pontos na carteira')

            elif velocidade_considerada <= RADAR_1 * 1.50:
                
                print(f'{placa_do_carro}')
                print(f'{proprietário_do_carro}')
                print(data_atual)
                print('multa grave')
                print('valor da multa: R$ 195,23')
                print('pontuação: 5 pontos na carteira')
            else:
                print(f'{placa_do_carro}')
                print(f'{proprietário_do_carro}')
                print(data_atual)
                print('multa gravíssima')
                print('valor da multa: R$ 880,41')
                print('pontuação: 7 pontos na carteira')
else:
    print('carro passou pelo o radar dentro do limite de velocidade')