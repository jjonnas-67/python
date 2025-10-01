#Faça um programa que leia o comrpimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comrpimento da hipotenusa.
import math
c1 = float(input('Comprimento do cateto oposto: '))
c2 = float(input('Comprimento do cateto adjacente: '))
hipo = c1**2 + c2**2
print(f'A hipotenusa vai medir {math.sqrt(hipo):.2f}')
