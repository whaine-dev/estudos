"""
Fatiamento de strings
 012345678
 Olá mundo
-987654321
Fatiamento [i:f:p] [::]
Obs.: a função len retorna a qtd 
de caracteres da str
"""

variavel = 'olá mundo'
print(len(variavel[-4]))
print(variavel[4:7])
print(variavel[4:-1]) #vai pegar a letra 'M' que é 4 e vai pegar a letra 'O' que é -1, ou seja, vai pegar as letras m, u, n, d
print(variavel[-8:-2]) #vai pegar a letra 'L' que é -8 e vai pegar a letra 'O' que é -2, ou seja, vai pegar as letras l, a, espaço, m, u, n
print(12 * '-')
triangulo = '.....'
print(triangulo[0])
print(triangulo[0:1])
print(triangulo[0:2])
print(triangulo[0:3])
print(triangulo[0:4])
print(len(triangulo))
print(variavel[0:len(variavel):1]) #vai pular as letras de 1 em 1
print(variavel[0:len(variavel):3]) #vai pular as letras de 3 em 3, ou seja, vai pegar a letra 0, depois a letra 3, depois a letra 6 e por fim a letra 9
print(variavel[0:9:1])
print(variavel[0:9:2])#vai pular as letras de 2 em 2, ou seja, vai pegar a letra 0, depois a letra 2, depois a letra 4, depois a letra 6 e por fim a letra 8
print(variavel[0:-10:-1])
print(variavel[::-1])