# Exercício 4 - Quantidade por Produto

import pandas as pd

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

unidades_por_produto = (
    df.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

print(unidades_por_produto)

# O primeiro da lista ordenada é o que lidera
print("Produto que lidera:", unidades_por_produto.index[0])
