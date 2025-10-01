frase = str(input('Digite uma frase: ')).strip().lower().replace('á', 'a').replace('à', 'a').replace('ã', 'a')
print(f'A letra A aparece {frase.count('a')} vezes na frase.')
print(f'A primeira letra A aparece na posição {frase.find('a')+1}')
print(f'A última letra a aparece na posição {frase.rfind('a')+1}')
