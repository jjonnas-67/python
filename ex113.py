#Funções aprofundadas em Python

def LeiaInt(msg):
    while True:
        try:
            num = int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mERRO: Por favor, digite um número inteiro válido.\033[m')
        except KeyboardInterrupt:
            print('\n\033[31mERRO: Usuário preferiu não informar esse número.\033[m')
            return 0
        else:
            return num

def LeiaFloat(msg):
    while True:
        try:
            num = float(input(msg))
        except (ValueError, TypeError):
            print('\033[31mERRO: Por favor, digite um número real válido.\033[m')
        except KeyboardInterrupt:
            print('\n\033[31mERRO: Usuário preferiu não informar esse número.\033[m')
            return 0
        else:
            return num
        

i = LeiaInt('Digite um Inteiro: ')
r = LeiaFloat('Digite um Real: ')
print(f'O valor inteiro digitado foi {i} e o real foi {r}')
