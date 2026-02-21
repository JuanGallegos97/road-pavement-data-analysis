import pandas as pd
import numpy as np

np.random.seed(42)

n = 400

material = np.random.choice(["Asfalto", "Hormigon"], n)

trafico = np.random.randint(200, 20000, n)
temperatura = np.random.uniform(10, 35, n)
lluvia = np.random.uniform(200, 3000, n)

espesor = []
costo = []
mantenimiento = []
vida = []

for m, t, temp, l in zip(material, trafico, temperatura, lluvia):
    
    if m == "Asfalto":
        e = np.random.uniform(5, 12)
        c = 20 + t*0.002 + l*0.001
        mnt = 800 + t*0.05 + l*0.02
        v = 8 + e*0.5 - t*0.0002 - l*0.0005
        
    else:
        e = np.random.uniform(15, 25)
        c = 40 + t*0.003 + l*0.0008
        mnt = 300 + t*0.02 + l*0.01
        v = 20 + e*0.6 - t*0.00015 - l*0.0002

    espesor.append(e)
    costo.append(c)
    mantenimiento.append(mnt)
    vida.append(v)

df = pd.DataFrame({
    "material": material,
    "trafico_diario": trafico,
    "temperatura": temperatura,
    "lluvia_anual": lluvia,
    "espesor_cm": espesor,
    "costo_m2": costo,
    "mantenimiento_anual": mantenimiento,
    "vida_util": vida
})

df.to_csv("calles.csv", index=False)

print("Dataset generado!")

