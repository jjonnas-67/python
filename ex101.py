#Funções para votação

def voto(x=0):
    opção = ''
    from datetime import date
    ano_atual = date.today().year
    idade = ano_atual - x

    if x == 0:
        opção = 'Idade inválida!'
    
    else:
        print(f'Com {idade} anos: ', end='')
        if idade < 16:
            opção = 'NÃO VOTA!'

        elif 16 <= idade < 18 or idade > 65:
            opção = 'VOTO OPCIONAL.'

        else:
            opção = 'VOTO OBRIGATÓRIO!'
    
    return opção
        
print('-' * 20)
i = int(input('Em que ano você nasceu? '))
print(voto(i))