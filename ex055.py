#Maior e Menor da Sequência

lista = []
for p in range(1, 6):
    peso = float(input(f'Peso da {p}ª pessoa:'))
    lista += [peso]
print(f'O maior peso foi {max(lista)}Kg')
print(f'O menor peso foi {min(lista)}Kg')
