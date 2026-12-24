"""
    A Wikipédia bloqueia requisições diretas do urllib (que é o que o pd.read_html(url) usa por baixo) quando não há um cabeçalho User-Agent identificando o cliente.
"""

# %%

from io import StringIO
import pandas as pd
import requests

url = "https://pt.wikipedia.org/wiki/Unidades_federativas_do_Brasil"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) EstudoPandas/1.0"
}

response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

dfs = pd.read_html(StringIO(response.text))

df_uf = dfs[1]
df_uf.to_csv("ufs.csv", sep=";", index=False)
df_uf