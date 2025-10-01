 #Números Primos

numero = int(input('Digite um número: '))
c = 0
for n in range(1, numero + 1):
    if numero % n == 0:
        print('\033[33m', end='')
        c += 1
    else:
        print('\033[31m', end='')
    print(n, end=' ')
print('\n\033[m''O número {} foi divisível {} vezes.'.format(numero, c))
if c == 2:
    print('E por isso ele É PRIMO!')
else:
    print('E por isso ele NÃO É PRIMO!')
