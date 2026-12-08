import pandas as pd

dados = {
    "Nome": ["Ana", "Bruno", "Carlos"],
    "Idade": [25, 30, 22]
}

df = pd.DataFrame(dados)

print(df)

print("\nMédia das idades:")
print(df["Idade"].mean())