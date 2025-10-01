#Analisador Completo

maioriddhomem = 0
somaidd = 0
homemvelho = ''
qtmulher = 0
for c in range(1, 5):
    print(f'----- {c}° PESSOA -----')
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).upper()

    somaidd += idade
    mediaidd = somaidd / 4

    if sexo == 'M':
        if idade > maioriddhomem:
            maioriddhomem = idade
            homemvelho = nome

    if sexo == 'F' and idade < 20:
        qtmulher += 1

    if qtmulher == 1:
        plural1 = 'é'
        plural2 = ''
    
    elif qtmulher >= 2:
        plural1 = 'são'
        plural2 = 'es'

print(f'A média de idade do grupo é de {mediaidd}')
print(f'O homem mais velho tem {maioriddhomem} anos e se chama {homemvelho}')
print(f'Ao todo {plural1} {qtmulher} mulher{plural2} com menos de 20 anos')
