#Cadastro de Jogador de Futebol

jogador = {}
gols = []

jogador['nome'] = input('Nome do jogador: ').capitalize()
partidas = int(input(f'Quantas partidas {jogador["nome"]} jogou? ')) #Quantidade de partidas

for p in range(0, partidas):
    gols.append(int(input(f'Quantos gols na partida {p}? '))) #Adiciona a quantidade de gols por partida em uma lista

jogador['gols'] = gols #Insere a lista gols dentro do dicionário
jogador['total'] = sum(gols) #Insere a soma de todos os gols dentro do dicionário

print('-=' * 30)
print(jogador) #Imprime o dicionário
print('-=' * 30)

for k, v in jogador.items():
    print(f'O campo {k} tem o valor {v}')

print('-=' * 30)
print(f'O jogador {jogador["nome"]} jogou {partidas} partidas.')

for p in range(0, partidas):
    print(f'=> Na partida {p}, fez {gols[p]} gols.')
print(f'Foi um total de {sum(gols)} gols')