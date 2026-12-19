import pandas as pd

df=pd.read_excel("dados/vendas.xlsx")

print(df.head())
linhas,colunas=df.shape
df.info()

