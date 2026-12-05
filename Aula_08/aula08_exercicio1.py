# Exercício 1 - Explorando a Tabela

import pandas as pd

df = pd.read_csv("vendas_aula08.csv", encoding="utf-8")

print("Três primeiras linhas:")
print(df.head(3))

print("Quantidade de registros:", len(df))
print("Nomes das colunas:", df.columns)
print("Produtos diferentes:", df["produto"].nunique())
