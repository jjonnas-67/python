#Tratando vários valores V1.0

numero = 1
cnumero = 0
s = 0

while numero != 999:
    numero = int(input('Digite um número [999 pra parar]: '))
    cnumero += 1
    s += numero
print(f'Você digitou {cnumero - 1} números e a soma entre eles foi {s - 999}')
