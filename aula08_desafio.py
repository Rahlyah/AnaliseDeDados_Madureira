import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt

# 1. Conecta o banco de dados
conexao = sqlite3.connect('vendas_online.db')
df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close()

# 2. CONVERTE A COLUNA 'valor_total' para Array NumPy
valores_array = df_pedidos['valor_total'].to_numpy()

media = np.mean(valores_array)
mediana = np.median(valores_array)
distancia = abs(media - mediana) / mediana

print(f'Média: R${media:.2f}')
print(f'Mediana: R${mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}%')

# Pilotagem do gráfico: Histograma
plt.hist(valores_array, bins=20, color='#008080', edgecolor='white')

plt.title('Distribuição do Valor Total')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de Produtos')
plt.show()


