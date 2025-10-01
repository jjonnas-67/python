#Estatísticas em produtos

total = 0
produtomaisdemil = 0
pmaisbarato = 0
nmaisbarato = ''
c = 0

while True:
    nproduto = str(input('Nome do produto: ')).capitalize()

    pproduto = float(input('Preço: R$'))
    total += pproduto
    c += 1
    pmaisbarato = pproduto
    
    if pproduto > 1000:
        produtomaisdemil += 1

    if c == 1:
        pmaisbarato = pproduto
        nmaisbarato = nproduto

    else:
        if pproduto < pmaisbarato:
            pmaisbarato = pproduto
            nmaisbarato = nproduto
    
    resposta = str(input('Quer continuar? [S/N] ')).upper().strip()
    while resposta != 'S' and resposta != 'N':
        resposta = str(input('Quer continuar? [S/N] ')).upper().strip()
    
    if resposta == 'N':
        break

print('---------- FIM DO PROGRAMA ----------')

print(f'O total da compra foi de R${total:.2f}')
print(f'Temos {produtomaisdemil} produto(s) custando mais de R$1000.00')
print(f'O produto mais barato foi {nmaisbarato}, que custa R${pmaisbarato:.2f}')
