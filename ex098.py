#Função de Contador

from time import sleep
def contador(i, f, p):
    print('-=' * 30)
    if p == 0:
        p = 1
    print(f'Contagem de {i} até {f} de {abs(p)} em {abs(p)}')

    if i < f:
        f += 1
    else:
        f -= 1
        
    for c in range(i, f, p):
        print(c, end=' ', flush=True)
        sleep(0.5)
    print('FIM!')

contador(1, 10, 1)
contador(10, 0, -2)
print('-=' * 30)
contador(int(input('Início: ')), int(input('Fim: ')), int(input('Passo: ')))