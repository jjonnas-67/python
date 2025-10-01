#Alistamento Militar

from datetime import date
anoatual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = anoatual - nasc
alist = nasc + 18
print(f'Quem nasceu em {nasc} tem {idade} anos em 2025.')

if idade > 18:
    print(f'Você já deveria ter se alistado há {anoatual - alist} ano(s).')
elif idade == 18:
    print(f'Você tem que se alistar IMEDIATAMENTE!')
else:
    print(f'Ainda falta(m) {alist - anoatual} ano(s) para o alistamento.')
    print(f'Seu alistamento será em {alist}')