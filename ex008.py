#Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.
m = float(input('Uma distância em metros: '))
print(f'A medida de {m}m é igual a {m*1000:.0f}mm, {m*100:.0f}cm, {m*10:.0f}dm,', end=' ')
print(f'{m/10}dam, {m/100}hm e {m/1000}km.')
