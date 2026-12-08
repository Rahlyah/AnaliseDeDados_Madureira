import pandas as pd

notas = pd.Series(
    [9.5, 8.0, 7.5, 9.0], 
    index=['João', 'Maria', 'Pedro', 'Ana'])

print(f"\nA nota de Maria é: {notas['Maria']}\n")
print(f"\nA nota de Pedro é: {notas['Pedro']}\n")

print(f"\nA Média das notas é: {notas.mean():.2f}\n")
print(f"\nA nota maior que 8 são: \n", notas[notas > 8])
print("\nResumo Estatístico:\n", notas.describe())
