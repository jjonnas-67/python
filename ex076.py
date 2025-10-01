listagem = ('Lápis', 1.75, 'Borracha', 2.00, 'Caderno', 21.00, 'Estojo', 25.00, 
            'Transferidor', 4.90, 'Compasso', 10.00, 'Mochila', 120.00, 'Canetas',
             22.30, 'Livro', 34.90)

print('=-=' * 20)
print('                  LISTAGEM DE PREÇOS')
print('=-=' * 20)

for item in range(0, len(listagem)):
        if item % 2 == 0:
            print(f'{listagem[item]:.<30}R${listagem[item + 1]:.2f}')