#Palpites para a Mega Sena

import random

print('-' * 30)
print('JOGAR NA MEGA SENA'.center(30))
print('-' * 30)

jogos = int(input('Quantos jogos você quer que eu sorteie? '))

print('-=' * 3, end='')
print(f'SORTEANDO {jogos} JOGOS'.center(20), end='')
print('-=' * 3)

for c in range(1, jogos + 1):
    numeros = random.sample(range(1, 61), 6)
    print(f'Jogo {c}: {sorted(numeros)}')

print('-=' * 5, end='')
print('< BOA SORTE! >')
print('-=' * 5, end='')