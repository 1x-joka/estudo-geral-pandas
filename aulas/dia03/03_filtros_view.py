"""
    Quando a gente filtra no DataFrame ele não retorna uma cópia desse df com as colunas/linhas filtradas, ele "aponta" para as colunas/linhas que a condição é verdadeira e mostra
        - Motivo: se fossemos gerenciar um banco de dados com grande vol de dados, eles seriam duplicados e guardados em mais uma variável e mostrado para nós, mas não, apenas é criada uma variável a mais que aponta/oculta o que não satisfaz a condição especificada para não sobrecarregar o processamento computacional
        - Se quiser fazer uma cópia, basta adicionar ".copy()" no final
"""

# %%

import pandas as pd

clientes = pd.read_csv("../../datas/clientes.csv", sep = ";")
clientes.head()

# Clientes que têm 0 pontos
filtro = clientes["qtdePontos"] == 0
clientes_zero = clientes[filtro]
clientes_zero