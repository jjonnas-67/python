#Valores únicos em uma Lista

valores = []

while True:
    valor = int(input('Digite um valor: '))

    if valor in valores:
        print('Valor duplicado! Não vou adicionar...')

    else:
        print('Valor adicionado com sucesso...')
        valores.append(valor)
    
    r = input('Quer continuar? [S|N] ').upper()

    while r != 'S' and r != 'N':
        print('Resposta ínvalida... Tente novamente.')
        r = input('Quer continuar? [S|N] ').upper()
    
    if r == 'N':
        break

print('=-=' * 20)
print(f'Você digitou os valores {valores}')