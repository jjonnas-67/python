#Validando entrada de dados em Python

def leiaInt(frase):
    print('-' * 20)
    while True:
        num = input(frase).strip()

        if num[0].isnumeric() or num[1].isnumeric():
            return int(num)
        
        else:
            print('\033[31;1mERRO! Digite um número inteiro válido.\033[m')
    
        
n = leiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {n}')