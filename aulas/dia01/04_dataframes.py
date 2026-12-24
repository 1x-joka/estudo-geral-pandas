"""
    DataFrame: "varal" que pendura as Series nele e nomeia cada (estende dados)
        - Conjunto de Series
        - Linha + Coluna (cada coluna uma série)
        - Pode-se estudar como uma matriz ou "planilha de excel"
"""

# %%

import pandas as pd

idades = [32, 38, 30, 30, 31, 35, 25, 29, 31, 37, 27, 23, 36, 33, 32]

nomes = ['Téo', 'Maria', 'José', 'Luís', 'Ana', 'Nah', 'Dani', 'Mah', 'Fer', 'Nanda', 'Naty', 'Nih', 'Pedro', 'Kozato', 'Tito']

series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)

df = pd.DataFrame()
df["idades"] = series_idades
df["nomes"] = series_nomes
df

df.iloc[0] # Todas as informações da pessoa na 1 linha (como uma Serie) (os índices dessa Serie são os nomes das minhas colunas do dataframe)
df.iloc[0]["nomes"] # O nome da 1 pessoa # df.iloc[0] --> Serie, então eu posso usar ["nomes"]