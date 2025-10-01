#Ficha do Jogador

def ficha( jogador = '<desconhecido>', gols = 0):
    print(f'O jogador {jogador} fez {gols} gols(s) no campeonato.')

print('-' * 20)
n = input('Nome do jogador: ').title().strip()
g = str(input('Número de gols: ')).strip()

if g.isnumeric():
    g = int(g)
else:
    g = 0

if n == '':
    ficha(gols=g)
else:
    ficha(n, g)
