# %%

import pandas as pd

df = pd.read_csv("../../datas/clientes.csv", sep = ";")

# Convertendo um tipo de coluna para outro (qtdePontos -> int -> float)
df["qtdePontos"].astype(float)

# Substituindo elementos do dataframe por algum específico e convertendo os registros para datetime
df["DtCriacao"] = pd.to_datetime(df["DtCriacao"]).replace({
    "0000-00-00 00:00:00.000": "2024-02-01 09:00:00.000",
    "2024-02-01 00:00:00.000": "2024-02-01 09:00:00.000"
})

# Retornando o mês corresponde (somente após converter)
df["DtCriacao"].dt.month_name()

# Retornando a hora corresponde (somente após converter)
df["DtCriacao"].dt.hour