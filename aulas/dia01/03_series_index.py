"""
    Índices da Serie funcionam como chaves dos dicionários.
        - Cada índice é vinculado aquele elemento/linha da série
        - Índices podem repetir
"""

# %%

import pandas as pd

idades = [32, 38, 30, 30, 31, 35, 25, 29, 31, 37, 27, 23, 36, 33, 32]

series_idades = pd.Series(idades)
series_idades

series_idades[0] # primeiro elemento da serie (igual com lista)
# series_idades[-1] --> KeyError

series_idades.iloc[0] # iloc falamos em posição, não em chave
series_idades.iloc[-1] # funciona, pois agora nós olhamos para as posições como em uma lista, não como uma chave em um dicionário
series_idades.iloc[:3]

indexs = ['Téo', 'Maria', 'José', 'Luís', 'Ana', 'Nah', 'Dani', 'Mah', 'Fer', 'Nanda', 'Naty', 'Nih', 'Pedro', 'Kozato', 'Tito']

series_idades = pd.Series(idades, index = indexs)
series_idades["Pedro"] # coleta o respectivo index (navegando nos índices, buscando um específico, independente da ordem)
series_idades.iloc[0] # coleta o primeiro index (navegando na ordem das linhas, ignora os índices)
series_idades.iloc[[0]] # coleta o primeiro index e seu respectivo elemento associado
series_idades.loc["Téo"] # mesmo efeito de ocultá-lo e trabalhar como: series_idades["Téo"], pois navega nos índices (mesmo efeito do que usar sem)