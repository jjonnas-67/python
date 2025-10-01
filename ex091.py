#Jogo de Dados em Python

from random import randint
from operator import itemgetter
from time import sleep

dados = {}

print('Valores sorteados:')

for j in range(1, 5):
    dados[f'jogador{j}'] = randint(1, 6)
    print(f'O jogador{j} tirou {dados[f"jogador{j}"]}')
    sleep(1)

print('-=' * 30)
print('== Ranking dos jogadores ==')

ranking = sorted(dados.items(), key=itemgetter(1), reverse=True)

for i, (nome, valor) in enumerate(ranking, start=1):
    print(f'{i}° lugar: {nome} com {valor}')
    sleep(1)
