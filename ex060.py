#Cálculo do Fatorial

from math import factorial

numero = int(input('Digite um número para calcular seu fatorial: '))
fatorial = factorial(numero)
print(f'Calculando {numero}! = ', end='')

while numero > 1:
    print(f'{numero} x ', end='')
    numero -= 1
    if numero == 1:
        print(f'{numero} = ', end='')

print(f'{fatorial}')
