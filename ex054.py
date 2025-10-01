#Grupo da Maioridade

cmenor = 0
cmaior = 0
from datetime import date
anoatual = date.today().year
for c in range(1, 8):
    nasc = int(input(f'Em que ano a {c}° pessoa nasceu? '))
    idade = anoatual - nasc
    if idade >= 18:
        cmaior += 1
    elif idade < 18:
        cmenor += 1
print(f'Ao todo tivemos {cmaior} pessoa(s) maior(es) de idade')
print(f'E também tivemos {cmenor} pessoa(s) menor(es) de idade')
