#Tuplas com Times de Futebol

timesbrasileirão = ('Atlético-MG', 'Bahia', 'Botafogo', 'Céara SC', 'Corinthians', 
                    'Cruzeiro', 'Flamengo', 'Fluminense', 'Fortaleza', 'Grêmio', 
                    'Internacional', 'Juventude', 'Mirassol', 'Palmeiras', 'Bragantino',
                    'Santos', 'Sport Recife', 'São Paulo', 'Vasco da Gama', 'EC Vitória')

print(f'Os 5 primeiros times são {timesbrasileirão[0:5]}')
print(f'Os 4 últimos são {timesbrasileirão[-4:]}')
print(f'Times em ordem alfabética : {sorted(timesbrasileirão)}')
print(F'O Flamengo está na {timesbrasileirão.index("Flamengo") + 1}° posição')
