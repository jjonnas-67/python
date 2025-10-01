#Jogo do Par ou Ímpar

from random import randint
print('=-=' * 10)
print('VAMOS JOGAR PAR OU ÍMPAR')
print('=-=' * 10)
escolhapc = randint(1, 10)
vitoriasjogador = 0

while True:
    njogador = int(input('Diga um valor: '))
    par_ou_impar = str(input('Par ou Ímpar? [P/I] ')).upper()
    print('-' * 20)
    print(f'Você jogou {njogador} e o computador {escolhapc}. Total de {njogador + escolhapc}...', end=' ')
    if (njogador + escolhapc) % 2 == 0:
        print('DEU PAR')
        print('-' * 20)
        if par_ou_impar == 'P':
            print('VOCÊ VENCEU!')
            print('Vamos jogar novamente...')
            print('=-=' * 10)
            vitoriasjogador += 1
        elif par_ou_impar != 'P':
            print('VOCÊ PERDEU!')
            print('=-=' * 10)
            break

    elif (njogador + escolhapc) % 2 != 0:       
        print('DEU ÍMPAR')
        print('-' * 20)
        if par_ou_impar == 'I':
            print('VOCÊ VENCEU!')
            print('Vamos jogar novamente...')
            print('=-=' * 10)
            vitoriasjogador += 1
        elif par_ou_impar != 'I':
            print('VOCÊ PERDEU!')
            print('=-=' * 10)
            break

print(f'GAME OVER! Você venceu {vitoriasjogador} vezes.')
