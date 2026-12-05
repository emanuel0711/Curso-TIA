# Exercício 6 - Exportando um Filtro

import pandas as pd

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

df["categoria"] = df["categoria"].fillna("Não informada")
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

vendas_acima_20 = df[df["valor_total"] > 20]

vendas_acima_20.to_csv("vendas_acima_20.csv", index=False, encoding="utf-8-sig")

print("Arquivo vendas_acima_20.csv salvo.")
