#Extraindo dados de uma Lista

valores = []
while True:
    valor = int(input('Digite um valor: '))
    valores.append(valor)

    r = str(input('Quer continuar? [S|N] ')).upper()

    while r != 'S' and r != 'N':
        print('Resposta inválida... Tente novamente.')
        r = str(input('Quer continuar? [S|N] ')).upper()
    
    if r == 'N':
        break

print(f'Você digitou {len(valores)} elementos.')
print(f'Os valores em ordem decrescente são {sorted(valores, reverse = True)}')

if 5 in valores:
    print('O valor 5 faz parte da lista!')

else:
    print('O valor 5 não faz parte da lista!')