#Análise de dados do grupo

print('-' * 30)
print('     CADASTRE UMA PESSOA')
print('-' * 30)

pessoascommaisde18 = 0
ndehomens = 0
mulhercommenosde20 = 0


while True:
    idade = int(input('Idade: '))
    if idade >= 18:
        pessoascommaisde18 += 1

    sexo = str(input('Sexo: [M/F] ')).upper()
    while sexo != 'M' and sexo != 'F':
        sexo = str(input('Sexo: [M/F] ')).upper()

    if sexo == 'M':
        ndehomens += 1
    
    elif sexo == 'F' and idade < 20:
        mulhercommenosde20 += 1

    print('-' * 30)

    resposta = str(input('Quer continuar? [S/N] ')).upper().strip()
    while resposta != 'S' and resposta != 'N':
        resposta = str(input('Quer continuar? [S/N] ')).upper().strip()

    print('-' * 30)

    if resposta == 'N':
        break

print('====== FIM DO PROGRAMA ======')
print(f'Total de pessoas com mais de 18 anos: {pessoascommaisde18}.')
print(f'Ao todo temos {ndehomens} homem(ns) cadastrado(s).')
print(f'E temos {mulhercommenosde20} mulher(es) com menos de 20 anos.')
