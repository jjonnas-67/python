#Contando vogais em Tupla

letra = ('a', 'e', 'i', 'o', 'u')
palavras = ('APRENDER', 'ESTUDAR', 'RACIOCINAR', 
            'PRATICAR', 'SOLUCIONAR', 'PROGRAMAR', 
            'PYTHON', 'PROGRAMADOR', 'MELHORAR')

for p in palavras:
    print(f'\nNa palavra {p} temos ', end='')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra.lower(), end=' ')