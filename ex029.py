#Escreva um programa que leia a velocidade de um carro.
#Se ele ultrapassoar 80km/h, mostre uma mensagem dizendo que ele foi multado.
#A multa vai custar R$7.00 por cada km acima do limite.
velocidade =float(input('Velocidade atual do carro: '))
multa = (velocidade - 80) * 7.00
if velocidade > 80:
    print(f'Infelizmente, por ultrapassar o limite de velocidade, você levará uma multa de R${multa:.2f}.')
else:
    print('Sua velocidade está dentro dos conformes... Pode continuar a sua viagem!')