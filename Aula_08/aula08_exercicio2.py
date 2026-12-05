# Exercício 2 - Selecionando Informações

import pandas as pd

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

df["categoria"] = df["categoria"].fillna("Não informada")
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

print(df[["produto", "valor_total"]])
