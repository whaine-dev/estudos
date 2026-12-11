"""
Interpolação básica de strings
s - string
d e i - int
f - float
x e X - Hexadecimal (ABCDEF0123456789)
"""
nome = 'whaine' #%s de string do nome
preco = 1030.0300330 #%f de float do preço 
variavel = '%s, o preço total foi R$%.2f' % (nome, preco)
print( variavel )
print( 'O hexadecimal de %d é %x' % (1500, 1500) )
