#Função que calcula área

def area(l, c):
    a = l * c
    print(f'A área de um terreno {l}x{c} é de {a}m².')

#Programa principal
print('Controle de terrenos')
print('-' * 15)

area(float(input('LARGURA (m): ')), 
     float(input('COMPRIMENTO (m): ')))
