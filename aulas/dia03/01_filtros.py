"""
    DataFrame pode se filtrar através de uma Serie
    & = E
    | = OU
"""

# Exemplo
brinquedo = pd.DataFrame(
    {
        "nome": ["teo", "nah", "mah"],
        "idade": [32, 35, 14],
        "uf": ["sp", "pr", "rj"]
    }
)

filtro = brinquedo["idade"] >= 18 # comparando cada elemento da Serie (brinquedo["idade"]) com escalar e retornando uma outra Serie com valores Booleanos que respeitam a condição lógica descrita
brinquedo[filtro] # comparando cada elemento booleano da Serie "filtro" com o DataFrame brinquedos, retornando apenas os True's

# %%
import pandas as pd

# Transações com mais de 50 pontos
df = pd.read_csv("../../datas/transacoes.csv", sep = ";")
df.head()

filtro = df["QtdePontos"] >= 50
df[filtro]

# Transações acima de 50 e abaixo de 100
filtro2 = (df["QtdePontos"] >= 50) & (df["QtdePontos"] < 100) # como se fosse o operador "AND" no SQL
df[filtro2]

# Transações igual a 1 ou 100
filtro3 = (df["QtdePontos"] == 1) | (df["QtdePontos"] == 100)
df[filtro3]

# Pontos entre 0 e 50 ou do ano de 2025 para frente
filtro4 = ((df["QtdePontos"] >= 0) & (df["QtdePontos"] <= 50)) | (df["DtCriacao"] >= '2025-01-01')
df[filtro4]