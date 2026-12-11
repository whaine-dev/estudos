"""Exercício – Sistema de Desconto

Pergunte ao usuário:

Nome

Valor do produto

Quantidade comprada

Calcule:

Total da compra (valor × quantidade)

Aplique desconto:

Se o total for maior que 500 → 10% de desconto

Senão → 5% de desconto

Mostre:

Nome

Total sem desconto

Valor do desconto

Total final

Mensagem dizendo qual desconto foi aplicado"""

nome: str = input('qual o seu nome?')
valor_do_produto = float(input('qual o valor do produto?'))
quantidade = float(input('quantidade:'))

total_da_compra = valor_do_produto * quantidade

desconto_com_10 = total_da_compra / 100 * 10
desconto_com_5 = total_da_compra / 100 * 5


valor_final_com_10 = total_da_compra - desconto_com_10
valor_final_com_5 = total_da_compra - desconto_com_5


print(nome)

if total_da_compra >= 500:
    print(f'valor com desconto de 10%')
    print(f'valor final: R${valor_final_com_10:.2f}')

else: 
    print(f'valor com desconto de 5%')
    print(f'valor final: R${valor_final_com_5:.2f}')
    print('aumente o valor até R$500,00 para odter o desconto de 10%')



