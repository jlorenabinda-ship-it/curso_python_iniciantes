import pandas as pd

# pd.Series (["Notebook", "Mouse", "Teclado"])

# pd.DataFrame ({
#     "Produto": ["Notebook", "Mouse", "Teclado"]
#     "Preço": [3500, 80, 150],
#     "Quantidade": [2, 10, 5]
# }
# df = pd.DataFrame(dados)
# df.to_excel ("dados/vendas.xlsx", index=False)

dados = {
    "ID": list(range(0,3)),
    "Produto": ["Notbook", "Mouse", "Teclado"],
    "Vendedor": ["Ana", "Carlos", "Kamila"],
    "Quantidade": [2,10,5],
    "Preço": [3500,80,150],
}
df = pd.DataFrame(dados)
df.to_excel("dados/vendas.xlsx", index=False)
