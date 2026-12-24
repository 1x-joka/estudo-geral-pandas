# %%

import pandas as pd

url = "https://pt.wikipedia.org/wiki/Unidades_federativas_do_Brasil"
dfs = pd.read_html(url)
dfs # retorna todas as tabelas que ele encontrou na URL em uma lista de DataFrames

df_uf = dfs[1] # escolhendo qual lista eu quero dentre as disponíveis no DataFrame
df_uf
df_uf.to_csv("ufs.csv" , sep = ";", index = False)