import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Cargar datos
df = pd.read_csv("calles.csv")

# Convertir texto a número (Asfalto=0, Hormigon=1)
df["material"] = df["material"].map({"Asfalto":0, "Hormigon":1})

# Variables predictoras (X) y variable objetivo (y)
X = df[["material","trafico_diario","temperatura","lluvia_anual","espesor_cm","costo_m2","mantenimiento_anual"]]
y = df["vida_util"]

# Separar entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Crear modelo
modelo = LinearRegression()
modelo.fit(X_train, y_train)

# Predicción
predicciones = modelo.predict(X_test)

# Error promedio
error = mean_absolute_error(y_test, predicciones)

print("\nError promedio del modelo (años):", round(error,2))

# Probar con un ejemplo nuevo
nueva_calle = [[1, 12000, 22, 1500, 20, 75, 500]]  # hormigon
vida_estimada = modelo.predict(nueva_calle)

print("\nVida útil estimada para nueva calle:", round(vida_estimada[0],1),"años")