'''Exercício 2: Controle de Estoque de E-commerce (Logística): um e-commerce começou o dia
 com 250 unidades de um smartphone no estoque. Durante o dia, foram vendidos 78 unidades e 
 chegaram mais 100 unidades de um fornecedor. Atualize a variável de estoque e exiba o saldo 
 final.'''


#produto
produto = input("digite o nome do produto: ")

#quantidade de estoque inicial
estoque = int(input("digite a quantidade de estoque inicial: "))

#quantidades vendidad no dia
vendidos = int(input("digite a quantidade vendida no dia: "))

# quantidade recebida pelo novo lote do fornecedor
recebidos = int(input("digite a quantidade recebida pelo novo lote pelo o fornecedor: "))

# atualização do estoque
estoque_final = estoque - vendidos + recebidos

print(f"estoque final do produto {produto} é: {estoque_final}")


