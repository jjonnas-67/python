#Lista composta e análise de dados

temp = []
princ = []
men = mai = 0

while True:
    temp.append(input('Nome: '))
    temp.append(float(input('Peso: ')))

    if len(princ) == 0:
        mai = men = temp[1]
    else:
        if temp[1] > mai:
            mai = temp[1]
        if temp[1] < men:
            men = temp[1]
        
    princ.append(temp[:])
    temp.clear()

    r = input('Quer continuar? [S|N] ').upper()

    while r != 'S' and r != 'N':
        print('Resposta inválida... Tente novamente.')
        r = input('Quer continuar? [S|N] ').upper()
    
    if r == 'N':
        break

print('-=' * 30)
print(f'Ao todo, você cadastrou {len(princ)} pessoa(s).')

print(f'O maior peso foi de {mai}Kg. Peso de ', end='')

for p in princ:
    if p[1] == mai:
        print(f'{p[0]}')

print(f'O menor peso foi de {men}Kg. Peso de ', end='')

for p in princ:
    if p[1] == men:
        print(f'{p[0]}')