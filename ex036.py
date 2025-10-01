#Empréstimo Bancário

valor = float(input('Informe o valor da casa: '))
salario = float(input('Por favor, informe seu sálario: '))
anos = int(input('Em quantos anos o(a) senhor(a) pretende pagar? '))
prestacaomensal = valor / (anos * 12)

if prestacaomensal >= salario * 0.3:
    print('Infelizmente a prestação mensal ultrapassa o valor do seu sálario. O seu empréstimo foi negado.')
else:
    print('O valor da prestação não excede o seu sálario. Seu empréstimo foi aprovado.')
