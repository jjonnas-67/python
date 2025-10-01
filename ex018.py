#Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
import math
angulo = float(input('Digite o ângulo que você deseja: '))
sin = math.sin(math.radians(angulo))
cos = math.cos(math.radians(angulo))
tan = math.tan(math.radians(angulo))
print(f'O ãngulo de {angulo} tem o SENO de {sin:.2f}')
print(f'O ãngulo de {angulo} tem o COSSENO de {cos:.2f}')
print(f'O ãngulo de {angulo} tem a TANGENTE de {tan:.2F}')