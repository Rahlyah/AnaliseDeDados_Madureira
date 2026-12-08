import sqlite3
import pandas as pd

# 1. Conectar ao banco de dados (ou criar automaticamente, se não existir):
conexao = sqlite3.connect('vendas_online.db')

# Abre o arquivo csv
df = pd.read_csv('vendas_produtos.csv')

# Pega o aruivo csv lido e armazena na tabela 'produtos' no bd:
df.to_sql('produtos', conexao, if_exists='replace', index=False)

