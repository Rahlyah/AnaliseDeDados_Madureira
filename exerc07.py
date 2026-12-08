# Vamos criar uma tabela de vendas de uma loja
import pandas as pd
dados = {
    'Vendedor': ['Ana', 'João', 'Maria', 'Carlos', 'Ana', 'João', 'Maria', 'Ana'],
    'Vendas': [1500, 2500, 1000, 3000, 2000, 2200, 500, 1800],
    'Idade': [25, 32, 28, 45, 25, 32, 28, 25]
}
df = pd.DataFrame(dados)
print(df)
print("\n")