import pandas as pd

dados = {
    "Nome": ["Ana", "Bruno", "Carlos", "Jonas", "Claudia"],
    "Idade": [25, 30, 22, 40, 35]
}

df = pd.DataFrame(dados)

print(df)

print("Maior idade:", df["Idade"].max())
print("Menor idade:", df["Idade"].min())
print("Mediana:", df["Idade"].median())