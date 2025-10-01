#Soma ímpares multíplos de três

c = 0
s = 0
for n in range(3, 500, 6):
    s += n
    c += 1
print(f'A soma de todos os {c} valores solicitados é {s}')
