#Faça um programa que leia três números e mostre qual é o maior e qual é o menor.
v1 = int(input('Digite o primeiro valor: '))
v2 = int(input('Digite o segundo valor: '))
v3 = int(input('Digite o terceiro valor: '))

if v1 > v2 > v3:
    print(f'O maior valor digitado foi {v1}')
    print(f'O menor valor digitado foi {v3}')
if v2 > v1 > v3:
    print(f'O maior valor digitado foi {v2}')
    print(f'O menor valor digitado foi {v3}')
if v3 > v2 > v1:
    print(f'O maior valor digitado foi {v3}')
    print(f'O menor valor digitado foi {v1}')
else:
    print(f'O maior valor digitado foi {v3}')
    print(f'O menor valor digitado foi {v2}')