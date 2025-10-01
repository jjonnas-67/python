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

def linha(tam = 42):
        return '-' * tam

def cabeçalho(txt):
        print(linha())
        print(txt.center(42))
        print(linha())

def menu(lista):
        cabeçalho('MENU PRINCIPAL')
        c = 1
        for item in lista:
                print(f'{c} - {item}')
                c += 1
        print(linha())
        opc = LeiaInt('Sua opção: ')
        return opc
