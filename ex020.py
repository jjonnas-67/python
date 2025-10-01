#Crie um programa que embaralhe uma lista de quatro alunos para escolher a ordem de uma apresentação.
from random import shuffle
n1 = str(input('Primeiro aluno: '))
n2 = str(input('Segundo aluno: '))
n3 = str(input('Terceiro aluno: '))
n4 = str(input('Quarto aluno: '))
lista = [n1, n2, n3, n4]
shuffle(lista)
print(f'A ordem da apresentação será: \n {lista}')
