#Gerenciador de Pagamentos

preço = float(input('Preço das compras: R$'))
print('''FORMAS DE PAGAMENTO:
[1] à vista dinheiro/cheque
[2] à vista cartão
[3] 2x no cartão
[4] 3x ou mais no cartão''')
opção = int(input('Qual é a opcão? '))

op1 = preço * 0.9
op2 = preço * 0.95
op3 = preço / 2
op4 = preço * 1.2

if opção == 1:
    print(f'Sua compra de R${preço:.2f} vai custar R${op1:.2f} no final.')
elif opção == 2:
    print(f'Sua compra de R${preço:.2f} vai custar R${op2:.2f} no final.')
elif opção == 3:
    print(f'Sua compra de R${preço:.2f} vai ser parcelada em 2x de R${op3:.2f}.')
elif opção == 4:
    parcelas = (int(input('Quantas parcelas? ')))
    total = op4 / parcelas
    print(f'Sua compra será parcelada em {parcelas}x de R${total} com JUROS.')
    print(f'Sua compra de R${preço:.2f} vai custar {op4:.2f} no final.')
else:
    print('Opção inválida, tente novamente!')
