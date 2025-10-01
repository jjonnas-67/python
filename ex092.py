#Cadastro de trabalhador em Python

from datetime import date
ano_atual = date.today().year
cadastro = {}

cadastro['nome'] = str(input('Nome: ')).strip()
cadastro['sexo'] = str(input('Sexo: ')).upper()
nascimento = int(input('Ano de nascimento: '))
cadastro['idade'] = ano_atual - nascimento
cadastro['ctps'] = int(input('Carteira de Trabalho (0 não tem): '))

if cadastro['ctps'] == 0:
    print('-=' * 30)
    for k, v in cadastro.items():
        print(f' - {k} tem o valor {v}')
    
elif cadastro['ctps'] != 0:
    cadastro['contratação'] = int(input('Ano de contratação: '))
    cadastro['salário'] = float(input('Salário: '))

    if cadastro['sexo'] == 'M':
        cadastro['aposentadoria'] = 65
    
    elif cadastro['sexo'] == 'F':
        cadastro['aposentadoria'] = 62

    print('-=' * 30)
    for k, v in cadastro.items():
        print(f' - {k} tem o valor {v}')
