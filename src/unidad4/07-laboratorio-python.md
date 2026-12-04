# 4.7 Laboratorio: diseños factoriales con Python

Este laboratorio reproduce los Ejemplos 4.3 y 4.4. Las transformaciones y el modelo de efectos aleatorios con un factor se tratan en el laboratorio de la Unidad 2 (Secciones 2.7.6 y 2.7.7). En `statsmodels`, la fórmula `A * B` equivale a `A + B + A:B`, es decir, a los efectos principales y su interacción.

## 4.7.1 Factorial de dos factores

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as st
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.graphics.factorplots import interaction_plot

vitc = pd.read_csv("datos/u4_vitc_temp_grosor.csv")

# Medias de celda
print(vitc.pivot_table(index="temperatura", columns="grosor",
                       values="vitc", aggfunc="mean").round(2))

modelo = smf.ols("vitc ~ C(temperatura) * C(grosor)", data=vitc).fit()
print(sm.stats.anova_lm(modelo, typ=2).round(4))
```

La gráfica de interacción (Sección 4.1.4):

```python
fig, ax = plt.subplots(figsize=(6, 4))
interaction_plot(vitc["temperatura"], vitc["grosor"].astype(str) + " mm",
                 vitc["vitc"], ax=ax, markers=["o", "s"], ms=8)
ax.set_xlabel("Temperatura (°C)")
ax.set_ylabel("Retención de vitamina C (%)")
ax.legend(title="Grosor")
plt.tight_layout()
plt.show()
```

Efectos simples (Sección 4.3.5). El HSD se calcula con el \\(CM\_E\\) del modelo factorial, que tiene 12 grados de libertad:

```python
cm_e, gl_e, n = modelo.mse_resid, modelo.df_resid, 3
medias = vitc.groupby(["grosor", "temperatura"])["vitc"].mean()

hsd = st.studentized_range.ppf(0.95, 3, gl_e) * np.sqrt(cm_e / n)
print(f"HSD (temperaturas dentro de cada grosor) = {hsd:.2f}")
for g in [3, 5]:
    m = medias[g]
    for t1, t2 in [(55, 65), (55, 75), (65, 75)]:
        dif = m[t1] - m[t2]
        print(f"{g} mm  {t1}-{t2}: {dif:6.2f} {'*' if abs(dif) > hsd else ''}")

lsd = st.t.ppf(0.975, gl_e) * np.sqrt(2 * cm_e / n)
print(f"\nLSD (grosores dentro de cada temperatura) = {lsd:.2f}")
for t in [55, 65, 75]:
    dif = medias[(5, t)] - medias[(3, t)]
    print(f"{t} °C  5-3 mm: {dif:6.2f} {'*' if abs(dif) > lsd else ''}")
```

Supuestos sobre los residuales:

```python
celdas = [g["vitc"] for _, g in vitc.groupby(["temperatura", "grosor"])]
print("Shapiro-Wilk:", st.shapiro(modelo.resid).pvalue.round(3))
print("Levene:", st.levene(*celdas, center="mean").pvalue.round(3))
```

## 4.7.2 Factorial \\(2^3\\)

```python
pard = pd.read_csv("datos/u4_pardeamiento.csv")
m3 = smf.ols("pardeamiento ~ C(temperatura) * C(grosor) * C(pretratamiento)",
             data=pard).fit()
print(sm.stats.anova_lm(m3, typ=2).round(4))
```

Las estimaciones de los efectos con la codificación \\(\pm 1\\) de la Sección 4.4.2. El coeficiente de regresión de cada columna codificada es la mitad del efecto:

```python
cod = pd.DataFrame({
    "T": np.where(pard["temperatura"] == 70, 1, -1),
    "G": np.where(pard["grosor"] == 5, 1, -1),
    "P": np.where(pard["pretratamiento"] == "Citrico", 1, -1),
    "y": pard["pardeamiento"],
})
m3c = smf.ols("y ~ T * G * P", data=cod).fit()
efectos = 2 * m3c.params.drop("Intercept")
print(efectos.round(3))
```

La tabla de medias de la interacción \\(TP\\):

```python
print(pard.pivot_table(index="temperatura", columns="pretratamiento",
                       values="pardeamiento", aggfunc="mean").round(2))
```

## 4.7.3 Práctica

1. Con los datos del Ejemplo 4.3, ajuste el modelo sin interacción (`vitc ~ C(temperatura) + C(grosor)`) y compare su \\(CM\_E\\) con el del modelo completo. Grafique los residuales del modelo aditivo contra los valores ajustados, distinguiendo los grosores con colores. ¿Qué patrón delata la interacción omitida?
2. En el Ejemplo 4.4, elimine del modelo las interacciones no significativas y vuelva a ajustarlo. ¿Cambian las conclusiones? ¿Cuántos grados de libertad gana el error?
3. Suponga que en el Ejemplo 4.3 las tres temperaturas fueron elegidas al azar de un intervalo de operación y el grosor es fijo. Con la tabla de `anova_lm`, recalcule a mano el estadístico \\(F\\) del grosor usando el denominador que indica la Sección 4.6 y compare su conclusión con la del modelo de efectos fijos.
