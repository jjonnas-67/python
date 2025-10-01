def metade(p = 0):
    return p / 2

def dobro(p = 0):
    return p * 2

def aumentar(p = 0, t = 0):
    return p + (p * t / 100)

def reduzir(p = 0, t = 0):
    return p - (p * t / 100)

def moeda(p = 0, m = 'R$'):
    return f'{m}{p:>.2f}'.replace('.', ',')