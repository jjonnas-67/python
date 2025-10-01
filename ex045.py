#Pedra, Papel e Tesoura

from random import randint
print('''Suas opções:
[0] PEDRA
[1] PAPEL
[2] TESOURA''')
escolha = int(input('Qual é a sua jogada? '))
itens = ('Pedra', 'Papel', 'Tesoura')
escolhapc = randint(0, 2)
print('''JO
KEN
PO!!!''')

print('-='*30)
print(f'Computador jogou {itens[escolhapc]}')
print(f'Jogador jogou {itens[escolha]}')
print('-='*30)

if escolha == escolhapc:
    print('EMPATE!!!')
elif escolha == 0 and escolhapc == 1:
     print('Computador VENCE!!!')
elif escolha == 0 and escolhapc == 2:
    print('Jogador VENCE!!!')
elif escolha == 1 and escolhapc == 0:
    print('Jogador VENCE!!!')
elif escolha == 2 and escolhapc == 0:
    print('Computador VENCE!!!')
elif escolha == 2 and escolhapc == 1:
    print('Jogador VENCE!!!')
elif escolha == 1 and escolhapc == 2:
    print('Computador VENCE!!!')
