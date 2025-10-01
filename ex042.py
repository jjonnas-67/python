#Analisando Triângulos V2.0

a = float(input('Primeiro segmento: '))
b = float(input('Segundo segmento: '))
c = float(input('Terceiro segmento: '))

if a < b + c and b < a + c and c < a + b:
    print('Os segmentos acima PODEM FORMAR um triângulo', end='')
    if a == b == c:
        print('EQUILÁTERO!')
    if a != b != c != a:
        print('ESCALENO')  
    else:
        print('ISÓSCELES')
else:
    print('Os segmentos acima não podem formar um triângulo!')