#Funçoes para sortear e somar

from random import randint
from time import sleep

def sort(lista):
    print(f'Sorteando 5 valores da lista:', end=' ')
    for c in range(0, 5):
        lista.append(randint(1, 10))
        print(f'{lista[c]}', end=' ', flush = True)
        sleep(0.5)
    print('PRONTO!')

def somaPar(lista):
    soma = 0
    for v in lista:
        if v % 2 == 0:
            soma += v
    print(f'Somando os valores pares de {numeros}, temos {soma}')

numeros = []
sort(numeros)
somaPar(numeros)