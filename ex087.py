#Matriz em Python V2

matriz = [[], [], []]
somapares = somacoluna = maivl2 = 0

for linha in range(3):
    for coluna in range(3):
        valor = int(input(f'Digite um valor para [{linha}, {coluna}]: '))
        matriz[linha].append(valor)

        if matriz[linha][coluna] % 2 == 0:
            somapares += matriz[linha][coluna]
        
        if linha == 1:
            if matriz[1][coluna] >= maivl2:
                maivl2 = matriz[1][coluna]

        if coluna == 2:
            somacoluna += matriz[linha][2]

print('-=' * 30)

for linha in range(3):
    for coluna in range(3):
        print(f'[{matriz[linha][coluna]:^5}]', end='')
    print()

print('-=' * 30)
print(f'A soma dos valores pares é {somapares}')
print(f'A soma dos valores da terceira coluna é {somacoluna}')
print(f'O maior valor da segunda linha é {maivl2}')
