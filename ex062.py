#Super Progressão Aritmética

print('Gerador de PA')
print('-=' * 10)

c = 1
t1 = int(input('Primeiro termo: '))
r = int(input('Razão da PA: '))
termo = t1
total = 0
termosamais = 10

while termosamais != 0:
    total += termosamais
    while c <= total:
        print(f'{termo}', end=' → ')
        termo += r
        c += 1
    print('PAUSA')
    termosamais = int(input('Quantos termos você quer mostrar a mais? '))
print('FIM!')
