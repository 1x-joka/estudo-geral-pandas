"""
    Em Series, cada uma é de um tipo:
        - A Serie idades é toda do tipo int
        - Se quiser outros tipos, crie outra Serie

    Describe retorna:
        - Quantidade de elementos
        - Média
        - Desvio padrão
        - Menor valor
        - 25%
        - 50% (mediana)
        - 75%
        - Maior valor
"""

# %%

idades = [32, 38, 30, 30, 31, 35, 25, 29, 31, 37, 27, 23, 36, 33, 32]

media = sum(idades) / len(idades)
print(f'Média: {media}')

desvio = 0
for idade in idades:
    desvio += (idade - media) ** 2

variancia = desvio / (len(idades) - 1)
print(f'Variância: {variancia}')

# Forma com Séries em pandas
import pandas as pd

series_idades = pd.Series(idades)
series_idades

# Métodos com Series
media_idades = series_idades.mean() # calculando a média das idades
media_idades

var_idades = series_idades.var() # calculando a variância das idades
var_idades

summary_idades = series_idades.describe() 
summary_idades