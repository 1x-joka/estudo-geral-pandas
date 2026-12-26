"""
    .isna() = retorna os que estão nulos
    .notna() = retorna os que não estão nulos = ~clientes["DtCriacao"].isna()
"""

# %%

import pandas as pd
import numpy as np

df = pd.read_csv("../../datas/transacao_produto.csv", sep = ";")
df

filtro = (df["IdProduto"] == 5) | (df["IdProduto"] == 11)
df[filtro]

# Outra maneira
filtro2 = df["IdProduto"].isin([5, 11])
df[filtro2]

# Quais clientes têm a data de criação registrada
clientes = pd.read_csv("../../datas/clientes.csv", sep = ";")
clientes

filtro3 = clientes["DtCriacao"].isna() # verifica quais estão nulos
clientes[filtro3]