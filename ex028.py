#Escreva um programa que faça o computador 'pensar' em um número inteiro entre 0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
#O programa deverá escrever na tela se o usuário perdeu ou venceu.
import random
lista = [0, 1, 2, 3, 4, 5]
escolhido = random.choice(lista)
print('Vou pensar em um número de 0 a 5, tente adivinhar qual é o número...')
numero = int(input('Qual foi o número que eu pensei? '))
if numero == escolhido:
    print('Parabéns! Você conseguiu me vencer.')
else:
    print('Infelizmente você não conseguiu acertar o número que eu pensei.')
print(f'O número que eu pensei foi {escolhido}.')