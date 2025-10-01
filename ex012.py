#Faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
p = float(input('Qual é o preço do produto? R$'))
print(f'O produto que custava R${p:.2f}, na promoção com desconto de 5% custará R${p*0.95:.2f}')
