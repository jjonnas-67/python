#Lista com pares e ímpares

numeros = [[], []]

for n in range(1, 8):
    num = int(input(f'Digite o {n}°. valor: '))

    if num % 2 == 0:
        numeros[0].append(num)
    
    else:
        numeros[1].append(num)
    
print('-=' * 30)
print(f'Os valores pares digitados foram: {sorted(numeros[0])}')
print(f'Os valores ímpares digitados foram: {sorted(numeros[1])}')