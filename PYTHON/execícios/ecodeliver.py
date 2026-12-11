'''Empresa: EcoDelivery Solutions

Ramo: Entregas de produtos sustentáveis e orgânicos em cidades grandes.
Problema atual: A empresa recebe centenas de pedidos por dia. Cada pedido contém: nome do cliente, endereço, lista de produtos e quantidade.
O problema é que a equipe de logística está perdendo muito tempo tentando calcular automaticamente quantos produtos estão em cada pedido e gerar um resumo diário.

O desafio para você em Python:

1: Criar um programa que receba uma lista de pedidos (cada pedido pode ser um dicionário ou algo parecido).
Gerar um relatório resumido que:
2: Mostre a quantidade total de cada produto que será entregue no dia.
Liste os clientes e os produtos que cada um pediu.
3: Opcional, mas bacana: permitir que o usuário adicione pedidos manualmente ao programa.'''


while True:
    print('\nBEM VINDO AO ECODELIVERT')
    print('coloque o que você dejesa em seu carinho')

    print('1 - frustas')
    L_fruta = ['maçã', 'banana', 'laranja', 'goiaba']
    print('2 - comida')

    L_comida = ['arroz', 'feijão', 'biscoito', 'macarão']
    print('3 - bebidas')
    L_bebidas = ['guaranar', 'suco de uva', 'água mineral', 'energetico']

    print('4 - carnes')
    L_carnes = ['carne moida', 'bife', 'picanha', 'patinho']

    opcao = input('digite a seção que deseja: ')
    L_adicionado = []

    if opcao == '1':
        print(L_fruta)
        print(L_adicionado[input('digite o que deseja')])

    elif opcao == '2':
        print(L_comida)

