#Conversor de Bases Númericas

import math
numero = int(input('Digite um número inteiro: '))
print('''Escolha uma das bases para conversão:')
[1] converter para BINÁRIO')
[2] converter para OCTAL')
[3] converter para HEXADECIMAL''')
opção = int(input('Sua opção: '))
op1 = bin(numero)
op2 = oct(numero)
op3 = hex(numero)

if opção == 1:
    print(f'{numero} convertido para BINÁRIO é igual a {op1[2:]}')
elif opção == 2:
    print(f'{numero} convertido para OCTAL é igual a {op2[2:]}')
elif opção == 3:
    print(f'{numero} convertido para HEXADECIMAL é igual a {op3[2:]}')
else:
    print('Opção inválida. Tente novamente.')
