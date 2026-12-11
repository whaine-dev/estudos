"""
Formatação básica de strings
s - string
d - int
f - float
.<número de dígitos>f
x ou X - Hexadecimal
(Caractere)(><^)(quantidade)
> - Esquerda
< - Direita
^ - Centro
= - Força o número a aparecer antes dos zeros
Sinal - + ou -
Ex.: 0>-100,.1f
Conversion flags - !r !s !a __repr__ __str__ __ascii__
"""
variavel = 'abc'
print(f'{variavel}')
print(f'{variavel: >10}')
print(f'{variavel: <10}')
print(f'{variavel: ^10}')
print(f'{variavel:_>10}')
print(f'{variavel:_<10}')
print(f'{variavel:_^10}')
print(f'{1000.8457783875838:+,.1f}')
print(f'{1000.8457783875838:0=+10,.1f}')
print(f'{1000.8457783875838:,.1f}')
print(f'{variavel!a}')