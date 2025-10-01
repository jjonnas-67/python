#Função que descobre o maior

from time import sleep

def mai_valor(*valores):

    if not valores:
        print('Parâmetros não informados')
    else:
        maior_valor = valores[0]
        print('-=' * 30)
        print('Analisando os valores passados...')
        for v in valores:
            print(v, end=' ', flush = True)
            sleep(0.8)
        if v >= maior_valor:
            maior_valor = v
        print()
        print(f'Foram informados {len(valores)} valores ao todo.')
        print(f'O maior valor informado foi {maior_valor}')

mai_valor(2, 9, 4, 5, 7, 1)
mai_valor(4, 7, 0)
mai_valor(1, 2)
mai_valor(6)
mai_valor(0) 