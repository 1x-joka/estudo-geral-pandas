"""
    Método --> com parênteses
    Atributo --> sem parênteses
"""

# %%

import pandas as pd

df_clientes = pd.read_csv("../../datas/clientes.csv", sep = ";")

# ========== AMOSTRAS ==========

df_clientes.head() # .head() = "limit = 5" no SQL
df_clientes.head(n = 10) # retorna os 10 primeiros registros (de cima pra baixo)
df_clientes.tail(10) # retorna os 10 últimos registros (de baixo para cima)
df_clientes.sample(10) # sorteando 10 registros

df_clientes.shape # não é um método, é um atributo (retorna uma tupla, com linha x coluna)
df_clientes.columns # retorna os nomes das minhas colunas
df_clientes.index # retorna quantos índices têm (-1)
df_clientes.info(memory_usage='deep') # retorna exatamente quanto de RAM o DataFrame está consumindo

df_clientes.dtypes # retorna uma Serie que mostra os valores da tipagem de cada coluna
df_clientes.dtypes["idCliente"] # como é uma série, pode-se usar os colchetes para ver o tipo da coluna específica
