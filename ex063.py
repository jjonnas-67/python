#Sequência de Fibonacci


print('=' * 40)
print('        Sequência de Fibonacci')
print('=' * 40)

t1 = 0
t2 = 1
termos = int(input('Quantos termos você quer mostrar? '))

print('~' * 40)
print(f'{t1} → {t2}', end=' → ')

c = 3
while c <= termos:
    t3 = t1 + t2
    print(f'{t3}', end=' → ')
    t1 = t2
    t2 = t3
    c += 1

print('FIM')
print('~' * 40)
