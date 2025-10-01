#Aprimorando os dicionários

jogador = {}
jogadores = []
gols = []

while True:
    jogador['nome'] = str(input('Nome do jogador: ')).title()
    partidas = int(input(f'Quantas partidas {jogador["nome"]} jogou? '))

    for p in range(0, partidas):
        gols.append(int(input(f'Quantos gols na partida {p + 1}? ')))

    jogador['gols'] = gols[:]
    jogador['total'] = sum(gols)
    jogadores.append(jogador.copy())
    gols.clear()

    r = str(input('Quer continuar? [S|N] ')).upper()

    while r != 'S' and r != 'N':
        print('Resposta inválida... Tente novamente.')
        r = str(input('Quer continuar? [S|N] ')).upper()
    
    if r == 'N':
        break

print('-=' * 40)
print((f'{"Cod":^5}{"Nome":^15}{"Gols":^20}{"Total":^10}'))
print('-' * 30)

for i, v in enumerate(jogadores):
    print(f'{i:^5}{v["nome"]:^15}{v["gols"]!s:^20}{v["total"]:^10}')
print('-' * 30)

while True:
    dados = int(input('Mostrar dados de qual jogador? (999 para parar) '))

    if dados == 999:
        print('FINALIZANDO...')
        break

    elif dados >= len(jogadores) or dados < 0:
        print(f'Não existe jogador com o código {dados}!')
        print('-' * 30)

    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {jogadores[dados]["nome"]}')
        for i in range(len(jogadores[dados]["gols"])):
            print(f'No jogo {i + 1} fez {jogadores[dados]["gols"][i]} gols')
        print('-' * 30)
print('<< VOLTE SEMPRE >>')