import pandas as pd

df=pd.read_excel("dados/vendas.xlsx")

# print(df.head())
# linhas,colunas=df.shape
# df.info()

df["Produto"]
df[["Produto","Preço"]]

df.loc[0,"Produto"] #rótulos
df.iloc[0,1] #posições
df.loc[df["Preço"]>500] #condição



