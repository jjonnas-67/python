#Soma dos pares

s = 0
c = 0
for n in range(1, 7):
    numero = int(input(f'Digite o {n}° valor: '))
    if numero % 2 == 0: 
        s += numero
        c += 1
print(f'A soma desse(s) {c} valor(es) par(es) é {s}')
