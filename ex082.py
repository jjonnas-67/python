#Dividindo valores em várias listas

valores = []
pares = []
ímpares = []
while True:
    valor = int(input('Digite um número: '))
    valores.append(valor)

    if valor % 2 == 0:
        pares.append(valor)

    else:
        ímpares.append(valor)

    r = input('Quer continuar? [S|N] ').upper().strip()

    while r != 'S' and r != 'N':
        print('resposta inválida... Tente novamente.')
        r = input('Quer continuar? [S|N] ').upper().strip()
    
    if r == 'N':
        break

valores.sort()
pares.sort()
ímpares.sort()

print(f'A lista completa é {valores}')
print(f'A lista de pares é {pares}')
print(f'A lista de ímpares é {ímpares}')