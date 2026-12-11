import random
import time
import emoji

print("Sorteio para apagar o quadro")
print("ALUNOS")


a1 = input("Digite o nome do aluno 1°: ")
a2 = input("Digite o nome do aluno 2°: ")
a3 = input("Digite o nome do aluno 3°: ")
a4 = input("Digite o nome do aluno 4°: ")

print(f"1 - {a1}")
print(f"2 - {a2}")
print(f"3 - {a3}")
print(f"4 - {a4}")

print("carregando...")
time.sleep(3)

alunos = [a1, a2, a3, a4]

v = random.randint(1, 4) #números
escolhido = random.choice(alunos) #elementos da lista

print(emoji.emojize(f"O aluno escolhido foi: {escolhido} 😂"))

