#Desenvolva um programa que pergunte a distância de uma viagem em Km. Calcule o preço da passagem, cobrando R$0.50 por km para viagens de até 200Km e R$0.45 para viagens mais longas.
distancia = float(input('Digite a distância de sua viagem: '))
p1 = 0.50 * distancia
p2 = 0.45 * distancia
print(f'Você está prestes a começar uma viagem de {distancia}Km.')
if distancia <= 200:
    print(f'O preço da passagem será de R${p1:.2f}')
else:
    print(f'o preço da passagem será de R${p2:.2f}')