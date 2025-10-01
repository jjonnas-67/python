#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de desconto.
s = float(input('Qual é o salário do funcionário? R$'))
sn = s * 1.15
print(f'Um funcionário que ganhava R${s:.2f}, com um aumento de 15%, passará a ganhar R${sn:.2f}.')
