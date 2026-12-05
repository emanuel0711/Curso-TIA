# Exercício 5 - Receita por Categoria

import pandas as pd

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

df["categoria"] = df["categoria"].fillna("Não informada")
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

receita_por_categoria = df.groupby("categoria")["valor_total"].sum()

print(receita_por_categoria)
