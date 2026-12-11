texto = '12'

print(texto.replace('12', '34').replace('34','00').replace('00', '12'))


valor_bruto = float(input('digite o valor do faturamento: ') #v
                    .replace('R$', '') #remove o R$
                    .replace('.', '') #remove o ponto
                    .replace(',', '.')) #troca , por .


imposto = valor_bruto * 0.15

print(f'o valor do imposto é R${imposto:,.2f}'#,:.f
      .replace(',', 'x') 
      .replace('.', ',')
      .replace('x','.'))
    