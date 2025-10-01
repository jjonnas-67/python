#Progressão Aritmética

print('=' * 40)
print('          10 TERMOS DE UMA P.A          ')
print('=' * 40)

t1 = int(input('Primeiro termo: '))
r = int(input('Razão: '))
for c in range(1, 11):
    print(t1 + (c - 1) * r, end=' → ')
print('FIM!')
