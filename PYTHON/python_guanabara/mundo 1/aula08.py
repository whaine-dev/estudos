frase = "Curso em Vídeo Python"

# Fatiamento
print(frase)              # imprime a frase completa
print(frase[9])           # pega o caractere na posição 9
print(frase[9:14])        # pega do índice 9 até 13
print(frase[0:21:2])      # pega de 0 a 20 pulando de 2 em 2
print(frase[15:])         # pega do índice 15 até o final
print(frase[:15])         # pega do início até o índice 14
print(frase[9::2])        # pega do índice 9 até o final pulando de 2 em 2
print("")
# Análise
print(len(frase))            # mostra o tamanho da frase
print(frase.count("o"))      # conta quantas vezes aparece "o"
print(frase.count("o",0,13)) # conta "o" do índice 0 ao 12
print(frase.find("Vídeo"))   # mostra onde começa a palavra "Vídeo"
print(frase.find("carro"))   # retorna -1 (não existe na frase)
print("Curso" in frase)      # verifica se existe "Curso" (True)
print("curdo" in frase)      # verifica se existe "curdo" (False)
print("")
# Transformação
print(frase.replace("Python", "Android"))  # substitui Python por Android
print(frase.upper())       # tudo em maiúsculo
print(frase.lower())       # tudo em minúsculo
print(frase.capitalize())  # primeira letra maiúscula
print(frase.title())       # primeira letra de cada palavra maiúscula
print("")
# Divisão
frase2 = "   Aprenda Python  "

print(frase2)             # frase com espaços
print(frase2.strip())     # remove espaços dos dois lados
print(frase2.rstrip())    # remove espaços da direita
print(frase2.lstrip())    # remove espaços da esquerda
print(frase.split())      # separa a frase em uma lista de palavras
print("")
# Junção
palavras = frase.split()   # transforma a frase em lista de palavras
print("-".join(palavras))  # junta as palavras com espaço