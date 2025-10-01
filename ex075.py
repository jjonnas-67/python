#Análise de dados em uma Tupla

numerospares = 0
n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
n3 = int(input('Digite mais um número: '))
n4 = int(input('Digite o último número: '))
numeros = (n1, n2, n3, n4)

print(f'Você digitou os valores {numeros}')
print(f'O valor 9 apareceu {numeros.count(9)} vez(es)')

if 3 in numeros:
    print(f'O valor 3 apareceu na {numeros.index(3) + 1}° posição')
else:
    print('O valor 3 não foi digitado')

print(f'Os valores pares digitados foram ', end='')

for n in numeros:
    if n % 2 == 0:
        numerospares += 1
print(numerospares)