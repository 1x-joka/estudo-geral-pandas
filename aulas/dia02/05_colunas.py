"""
    SELECT * FROM df = df
    SELECT idCliente FROM df = df[["idCliente"]]
    SELECT * FROM df LIMIT 5 = df.head()
    SELECT idCliente, qtPontos FROM df LIMIT 5 = df[["idCliente", "qtPontos"]].head()
    SELECT idCliente, idTransacao, qtPontos FROM df LIMIT 5 = df[["idCliente", "idTransacao", "qtPontos"]].head()
"""

# %%

import pandas as pd

df = pd.read_csv("../../datas/transacoes.csv", sep = ";")

# ========== RENOMEANDO COLUNAS ==========

renamed_columns = {
    "qtdePontos": "qtPontos",
    "descSistemaOrigem": "SistemaOrigem"
}

df.rename(columns = renamed_columns, inplace = True) # columns = {"nome antigo" : "nome novo"} ; Cria um DataFrame novo com essa alteração (depende da mudança); inplace --> altera o próprio DataFrame, sem precisar reatribuir
df

# ========== SELECIONANDO COLUNAS ESPECÍFICAS ==========

df["idCliente"] # retorna uma Serie (me mostra a coluna idCliente)
df[["idCliente"]] # retorna um DataFrame (por ter uma lista)
df[["idCliente", "qtPontos"]] # retorna duas colunas

colunas = ["idCliente", "qtPontos"]
df[colunas]

# ========== COLUNAS EM ORDEM ALFABÉTICA ==========
colunas2 = list(df.columns) # tratando como lista as colunas
colunas2.sort()
colunas2
df = df[colunas2]
df