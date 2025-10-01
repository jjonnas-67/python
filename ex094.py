#Unindo dicionários e listas

pessoas = []
pessoa = {}
mediaidd = media = 0
nome_mulheres = ''
acima_da_media = []

while True:
    pessoa['nome'] = input('Nome: ').title().strip()
    pessoa['sexo'] = input('Sexo: [M|F] ').upper()

    while pessoa['sexo'] != 'M' and pessoa['sexo'] != 'F':
        print('ERRO! Por favor, digite apenas M ou F.')
        pessoa['sexo'] = input('Sexo: [M|F] ').upper()

    if pessoa['sexo'] == 'F':
        nome_mulheres += pessoa['nome'] + ', '

    pessoa['idade'] = int(input('Idade: '))
    mediaidd += pessoa['idade']

    pessoas.append(pessoa.copy())

    r = input('Quer continuar? [S|N] ').upper()

    while r != 'S' and r != 'N':
        print('ERRO! Responda apenas S ou N.')
        r = input('Quer continuar? [S|N] ').upper()
    
    if r == 'N':
        break

media = mediaidd / len(pessoas)

for pessoa in pessoas:
    if pessoa['idade'] > media:
        acima_da_media.append(pessoa.copy())

print('-=' * 30)
print(f'A) Ao todo temos {len(pessoas)} pessoa(s) cadastrada(s).')
print(f'B) A média de idade é de {media:.2f} anos.')
print(f'C) As mulheres cadastradas foram {nome_mulheres[:-2]}')
print(f'D) Lista das pessoas que estão acima da média:')

for pessoa in acima_da_media:
    for k, v in pessoa.items():
        print(f'{k} = {v}', end='; ')
    print()
      