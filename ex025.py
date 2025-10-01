#Crie um programa que leia o nome de uma pessoa e diga se ela ten "SILVA" no nome.
nome = str(input('Qual é o seu nome completo? ')).strip()
print('Seu nome tem Silva?', 'SILVA' in nome.upper().split())