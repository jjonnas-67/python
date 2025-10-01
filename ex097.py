#Um print especial

def escreva(msg):
    tam = len(msg) + 4
    print('~' * tam)
    print(f'{msg.center(len(msg) + 4)}')
    print('~' * tam)

escreva('Olá Mundo!')
escreva('Bom Dia!')
escreva('José Jonnas!')