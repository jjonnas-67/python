#Função para Fatorial

def fatorial(num, show = False):
    f = 1
    print('-' * 30)
    for n in range(num, 0, -1):
        if show:
            if n > 1:
                print(f'{n}', end=' X ')
            else:
                print(f'{n}', end=' = ')
        f *= n
    return f

print(fatorial(5, show = True))