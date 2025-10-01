#Número por Extenso

numporext = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez')
resposta = 'S'

while resposta == 'S':
    numero = int(input('Digite um número entre 0 e 10: '))
    while not 0 <= numero <= 10:
        print('Tente novamente.', end=' ')
        numero = int(input('Digite um número entre 0 e 10: '))

    print(f'Você digitou o número {numporext[numero]}')
    resposta = input('Você quer continuar? [S/N] ').upper()