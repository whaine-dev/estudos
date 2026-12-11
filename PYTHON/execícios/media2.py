media_1 = float(input('Digite a primeira nota:'))
media_2 = float(input('Digite a segunda nota:'))
media_3 = float(input('Digite a terceira nota:'))

media_final = ( media_1 + media_2 + media_3 ) / 3

if media_final < 5:
    print(f'sua média final é {media_final:.2f}')
    print('parabens, você foi reprovado!')

elif media_final <7:
    print(f'sua média final é {media_final:.2f}')
    print('parabens, você está de recuperação.')

else:
    print(f'sua média final é {media_final:.2f}')
    print('parabens, você foi aprovado!')