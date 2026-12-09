import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt

# 1. Conecta o banco de dados
conexao = sqlite3.connect('vendas_online.db')

df_produtos = pd.read_sql_query('SELECT * from PRODUTOS', conexao)

# 2. CONVERTE A COLUNA 'preco' para Array NumPy
precos_array = df_produtos['preco'].to_numpy()

print(type(precos_array), '-> Total:', len(precos_array))

# Calculano a distância nos prços da loja
media   = np.mean(precos_array)
mediana = np.median(precos_array)

distancia = (media - mediana) / mediana
print(f'Média: R${media:.2f}')
print(f'Mediana: R${mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}%')

# Como Interpretar essa Distância
if abs(distancia) <= 0.10:      # Até 10%​
    print('A média é confiável!')
elif abs(distancia) < 0.25:     # Entre 10% e 25%​
    print('Influência moderada de valores extremos.')
else:                           # 25% ou mais​
    print('Média NÃO confiável! Use a mediana como referência.')
    
# Pilotagem do gráfico: Histograma
plt.hist(precos_array, bins=20, color='#008080', edgecolor='white')
# Teste mudar para 10 ou 30 e veja a diferença!​
plt.title('Distribuição dos Preços dos Produtos')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de Produtos')
plt.show()