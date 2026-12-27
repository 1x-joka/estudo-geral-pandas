"""
    ---------- OUTRA OPÇÃO ----------
        - extremamente mais custoso e menos utilizado
    nova_coluna = []

    for i in df["qtdePontos"]:
        nova_coluna.append(i + 100)

    nova_coluna

    ---------- NUMPY ----------
    - Biblioteca que, uma das funcionalidades, é fazer contas matemáticas extremamente mais rápido do que se importasse quaisquer outras bibliotecas de matemática ou se usasse métodos
    - É comum usar essas transformações (arctg, log, etc.) para deixar a distribuição menos assimétrica, fazendo suposições de um modelo de machine learning, análise ou técnica estatística
"""

# %%

import pandas as pd
import numpy as np

df = pd.read_csv("../../datas/clientes.csv", sep = ";")
df.head()

# Adicionando 100 pontos e criando uma nova coluna
df["PontosCem"] = df["qtdePontos"] + 100
df

# Adicionando 100 pontos e substituindo
df["qtdePontos"] = df["qtdePontos"] + 100
df

# Quem tem email ou twitch
df["EmailTwitch"] = df["flEmail"] + df["flTwitch"] # Somando os números 0 e 1, tem que ter a mesma dimensão
df

# Quem tem email e twitch
df["EmailTwitch"] = df["flEmail"] * df["flTwitch"]
df

# Quantas redes sociais a pessoa têm cadastrada
df["qtdeSocial"] = df["flEmail"] + df["flTwitch"] + df["flYouTube"] + df["flBlueSky"] + df["flInstagram"]
df

# Se a pessoa tem todas as redes sociais
df["TodasSocial"] = df["flEmail"] * df["flTwitch"] * df["flYouTube"] * df["flBlueSky"] * df["flInstagram"]
df

# Transformando a coluna
# - Aplicando logaritmo (importa o numpy)
df["LogPontos"] = np.log(df["qtdePontos"])
df["LogPontos"].describe()

# Podemos ver o quão mais assertivo fica através de gráficos
import matplotlib.pyplot as plt

plt.hist(df["qtdePontos"])
plt.grid(True)
plt.show()

plt.hist(df["LogPontos"])
plt.grid(True)
plt.show()