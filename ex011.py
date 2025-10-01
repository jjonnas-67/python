#Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2m².
l = float(input('Largura da parede: '))
h = float(input('Altura da parede: '))
a = l * h
print(f'Sua parede tem uma dimensão de {l}x{h} e sua área é de {a:.2f}m².')
print(f'Para pintar essa parede, você precisará de {a / 2:.2f}l de tinta.')
