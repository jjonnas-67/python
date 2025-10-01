#Maior e Menor valores na Lista

import math
valores = []
pos_maior = []
pos_menor = []

for num in range(0, 5):
    valores.append(int(input(f'Digite um valor para a Posição {num}: ')))

for p, v in enumerate(valores):
    if v == max(valores):
        pos_maior.append(p)
    
    if v == min(valores):
        pos_menor.append(p)

print('=-=' * 20)
print(f'Você digiou os valores {valores}')
print(f'O maior valor digitado foi {max(valores)} nas posições {pos_maior}')
print(f'O menor valor digitado foi {min(valores)} nas posições {pos_menor}')