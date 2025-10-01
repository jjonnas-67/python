#Progressão Aritmética V2.0

print('Gerador de PA')
print('-=' * 10)

c = 1
t1 = int(input('Primeiro termo: '))
r = int(input('Razão da PA: '))

while c <= 10:
    print(t1 + (c - 1) * r, end=' → ')
    c += 1
print('FIM')
