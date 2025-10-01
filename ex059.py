#Criando um Menu de Opções

v1 = int(input('Primeiro valor: '))
v2 = int(input('Segundo valor: '))
opção = 0

while opção != 5:
    print('''      [ 1 ] SOMAR
      [ 2 ] MULTIPLICAR
      [ 3 ] MAIOR
      [ 4 ] NOVOS NÚMEROS
      [ 5 ] SAIR DO PROGRAMA''')
    opção = int(input('>>>>> Qual é a sua opção? '))

    if opção == 1:
        print(f'A soma entre {v1} e {v2} é {v1 + v2}')
    
    elif opção == 2:
        print(f'O resultado de {v1} x {v2} é {v1 * v2}')

    elif opção == 3:
        if v1 > v2:
            print(f'Entre {v1} e {v2} o maior valor é {v1}')
        elif v2 > v1:
            print(f'Entre {v1} e {v2} o maior valor é {v2}')
        else:
            print(f'Não existe maior valor entre {v1} e {v2}')

    elif opção == 4:
        print('Informe os números novamente:')
        v1 = int(input('Primeiro valor: '))
        v2 = int(input('Segundo valor: '))

    elif opção == 5:
        print('Finalizando...')

    else:
        print('Opção inválida! Tente novamente.')
    print('=-=' * 20)
print('Fim do programa! Volte sempre!')
