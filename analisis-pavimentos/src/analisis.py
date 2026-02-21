import pandas as pd

df = pd.read_csv("calles.csv")

print("\nPrimeras filas:")
print(df.head())

print("\nInformación del dataset:")
print(df.info())

print("\nEstadísticas:")
print(df.describe())

print("\nPromedio por material:")
print(df.groupby("material").mean())