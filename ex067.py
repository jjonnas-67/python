#Tabuada V3.0

while True:
    valor = int(input('Quer ver a tabuada de qual valor? '))
    print('-' * 40)
    if valor >= 0:
        for n in range(1, 11):
            print(f'{valor} x {n} = {valor * n}')
        print('-' * 40)
    elif valor <= -1:
        break
print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')
