# %%

import pandas as pd

df = pd.read_csv("../../datas/clientes.csv") # importando o arquivo para o DataFrame
df.to_csv("clientes.csv", index = False) # salvando o arquivo todo em .csv, menos o índice
df.to_parquet("clientes.parquet", index = False) # salvando em .parquet (arquivo binário)
df.to_excel("clientes.xlsx", index = False)