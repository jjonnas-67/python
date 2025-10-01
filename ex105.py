#Analisando e gerando Dicionários

def notas(*dados, sit=False):
    resultado = {}
    media = sum(dados) / len(dados)

    resultado['total'] = len(dados)
    resultado['maior'] = max(dados)
    resultado['menor'] = min(dados)
    resultado['média'] = media
    
    if sit:
        if media < 6:
            resultado['situação'] = 'RUIM'
        
        elif media < 7:
            resultado['situação'] = 'RAZOÁVEL'
        
        elif media < 9:
            resultado['situação'] = 'BOA'
        
        elif media <= 10:
            resultado['situação'] = 'ÓTIMA'
        
        else:
            resultado['situação'] = 'PÉSSIMA'
    
    return resultado

resp = notas(5.5, 2.5, 10, 6.5, sit=True)
print(resp)
