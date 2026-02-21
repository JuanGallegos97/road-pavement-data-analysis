import pandas as pd
import matplotlib
matplotlib.use('Agg')  # <- importante para evitar errores de entorno
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("calles.csv")

# Vida útil por material
plt.figure()
sns.boxplot(data=df, x="material", y="vida_util")
plt.title("Vida útil según material")
plt.savefig("vida_util.png")
plt.close()

# Costo por material
plt.figure()
sns.boxplot(data=df, x="material", y="costo_m2")
plt.title("Costo de construcción por material")
plt.savefig("costo.png")
plt.close()

# Mantenimiento
plt.figure()
sns.boxplot(data=df, x="material", y="mantenimiento_anual")
plt.title("Costo de mantenimiento por material")
plt.savefig("mantenimiento.png")
plt.close()

print("Graficas generadas correctamente")