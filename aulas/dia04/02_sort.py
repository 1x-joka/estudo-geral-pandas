"""
    -------- SORT.VALUES() --------
    - Cria um dataframe novo, não altera o principal
"""

# %%

import pandas as pd

clientes = pd.read_csv("../../datas/clientes.csv", sep = ";")

# Ordenando em ordem crescente
clientes["qtdePontos"].sort_values()

# Retornando quem é o cliente de maior ponto
max_pontos = clientes["qtdePontos"].max()
filtro = clientes["qtdePontos"] == max_pontos
clientes[filtro]

# - Outra forma: Ordenando em ordem decrescente e retornando os 5 primeiros
clientes.sort_values(by = "qtdePontos", ascending = False).head()

# Retornando quais são os 5 clientes com mais pontos e seu respectivo ID
clientes.sort_values(by = "qtdePontos", ascending = False).head()["idCliente"]

# E SE HOUVER EMPATE DE PONTOS?
# Ex.:

brinquedo = pd.DataFrame(
    {
        "nome": ["teo", "ana", "ana", "nah", "jose"],
        "idade": [32, 43, 35, 42],
        "salario": [2345, 4533, 3245, 4533]
    }
)

brinquedo.sort_values(by = ["salario", "idade"], ascending = [False, True]) # salário decrescente e idade crescente