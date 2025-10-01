#Jogo da Adivinhação V2.0

import random

tentativas = 0

print('Sou seu computador...')
print('''Acabei de pensar em um número entre 0 e 10.
Será que você consegue adivinhar qual foi?''')
palpite = int(input('Qual é o seu palpite? '))
escolhapc = random.randint(0, 11)

while palpite != escolhapc:
    tentativas += 1

    if palpite > escolhapc:
        print('Menos... Tente mais uma vez.')
        palpite = int(input('Qual é o seu palpite? '))

    elif palpite < escolhapc:
        print('Mais... Tente mais uma vez.')
        palpite = int(input('Qual é o seu palpite? '))

print(f'Acertou com {tentativas + 1} tentativas. Parabéns!')
