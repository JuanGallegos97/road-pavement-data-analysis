# Predicción de Vida Útil de Pavimentos Urbanos

## Descripción del proyecto

Este proyecto analiza el comportamiento estructural y económico de pavimentos urbanos de **asfalto y hormigón** mediante técnicas de análisis de datos y aprendizaje automático.

El objetivo es apoyar la toma de decisiones en planificación vial, estimando la durabilidad del pavimento según condiciones de operación y clima.

---

## Tecnologías utilizadas

* Python
* Pandas
* Matplotlib / Seaborn
* Scikit-learn

---

## Análisis realizado

Se desarrolló un flujo completo de ciencia de datos:

1. Generación de dataset simulado basado en criterios de ingeniería civil
2. Análisis exploratorio de datos
3. Visualización comparativa entre materiales
4. Entrenamiento de modelo predictivo
5. Evaluación de precisión del modelo

---

## Resultados principales

### Comparación de materiales

* El asfalto presenta menor costo inicial pero alto mantenimiento
* El hormigón presenta mayor costo inicial pero mayor durabilidad

### Modelo predictivo

Se entrenó un modelo de regresión lineal para estimar la vida útil del pavimento.

Error promedio (MAE): **0.1 años**

---

## Aplicación práctica

El modelo permite estimar la vida útil de una vía antes de su construcción, facilitando decisiones de inversión pública basadas en datos.

---

## Cómo ejecutar el proyecto

```bash
pip install -r requirements.txt
python src/generar_datos.py
python src/analisis.py
python src/graficas.py
python src/modelo.py
```

---

## Autor

Proyecto desarrollado como práctica de portafolio en análisis de datos aplicado a ingeniería civil.
