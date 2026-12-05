# Exercício 3 - Filtrando Vendas

import pandas as pd

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

df["categoria"] = df["categoria"].fillna("Não informada")
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

print("Vendas acima de R$ 20:")
print(df[df["valor_total"] > 20])

print("Registros de caneta:")
print(df[df["produto"] == "Caneta"])
