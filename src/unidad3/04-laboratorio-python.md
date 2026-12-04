# 3.4 Laboratorio: diseños de bloques con Python

Este laboratorio reproduce los Ejemplos 3.1 a 3.3. El código sigue la estructura del laboratorio 2.7; solo cambia la fórmula del modelo.

## 3.4.1 Bloques completos al azar

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as st
import statsmodels.api as sm
import statsmodels.formula.api as smf

lotes = pd.read_csv("datos/u3_mango_lotes.csv")
orden = ["Solar", "Conveccion", "Tunel", "Infrarrojo"]
lotes["metodo"] = pd.Categorical(lotes["metodo"], categories=orden)
assert lotes["metodo"].notna().all()

# Tabla de doble entrada como en el texto
print(lotes.pivot(index="metodo", columns="lote", values="humedad"))

dbca = smf.ols("humedad ~ C(metodo) + C(lote)", data=lotes).fit()
print(sm.stats.anova_lm(dbca, typ=2).round(4))
```

Para ver el efecto de ignorar los bloques, se ajusta el modelo de un factor con los mismos datos y se calcula la eficiencia relativa:

```python
dca = smf.ols("humedad ~ C(metodo)", data=lotes).fit()
print(sm.stats.anova_lm(dca, typ=2).round(4))

k, b = 4, 5
tabla = sm.stats.anova_lm(dbca, typ=2)
cm_b = tabla.loc["C(lote)", "sum_sq"] / (b - 1)
cm_e = dbca.mse_resid
er = ((b - 1) * cm_b + b * (k - 1) * cm_e) / ((k * b - 1) * cm_e)
print(f"Eficiencia relativa DBCA/DCA = {er:.2f}")
```

La prueba de Tukey de `statsmodels` (`pairwise_tukeyhsd`) usa el error de un solo factor, de modo que para un diseño con bloques se calcula el HSD con el \\(CM\_E\\) del modelo correcto:

```python
medias = lotes.groupby("metodo", observed=True)["humedad"].mean()
q = st.studentized_range.ppf(0.95, k, dbca.df_resid)
hsd = q * np.sqrt(cm_e / b)
print(f"HSD = {hsd:.3f}")
for i, a in enumerate(orden):
    for c in orden[i + 1:]:
        dif = medias[a] - medias[c]
        print(f"{a:>10} - {c:<10} {dif:6.2f}  {'*' if abs(dif) > hsd else ''}")
```

Gráfica de perfiles para revisar la aditividad (Actividad 3.1):

```python
fig, ax = plt.subplots(figsize=(6, 4))
for metodo, grupo in lotes.groupby("metodo", observed=True):
    ax.plot(grupo["lote"], grupo["humedad"], marker="o", label=metodo)
ax.set_xlabel("Lote")
ax.set_ylabel("Humedad residual (%)")
ax.legend()
plt.tight_layout()
plt.show()
```

## 3.4.2 Un dato faltante

Si se pierde la charola del lote 3 con secado solar, basta ajustar el mismo modelo sin esa fila. Con datos desbalanceados conviene usar sumas de cuadrados de tipo II o III, que miden el efecto de cada factor ajustado por el otro:

```python
incompleto = lotes.drop(lotes[(lotes["lote"] == 3) & (lotes["metodo"] == "Solar")].index)
modelo_inc = smf.ols("humedad ~ C(metodo) + C(lote)", data=incompleto).fit()
print(sm.stats.anova_lm(modelo_inc, typ=2).round(4))
```

## 3.4.3 Cuadro latino y grecolatino

```python
cuadro = pd.read_csv("datos/u3_mango_cuadro.csv")
assert set(cuadro["metodo"]) == set(orden), "etiquetas de método inesperadas"
print(cuadro.pivot(index="dia", columns="operador", values="letra"))

latino = smf.ols("tiempo ~ C(metodo) + C(dia) + C(operador)", data=cuadro).fit()
print(sm.stats.anova_lm(latino, typ=2).round(4))

greco = smf.ols("tiempo ~ C(metodo) + C(dia) + C(operador) + C(lote)", data=cuadro).fit()
print(sm.stats.anova_lm(greco, typ=2).round(4))
```

Observe que la suma de cuadrados del método es la misma en los dos modelos: es la consecuencia práctica de la ortogonalidad del cuadro grecolatino.

## 3.4.4 Generar y aleatorizar un cuadrado latino

```python
def cuadrado_latino_aleatorio(p, rng):
    if not 2 <= p <= 26:
        raise ValueError("el orden debe estar entre 2 y 26")
    base = np.array([[(i + j) % p for j in range(p)] for i in range(p)])  # cíclico
    base = base[rng.permutation(p), :]          # permuta renglones
    base = base[:, rng.permutation(p)]          # permuta columnas
    letras = np.array(list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:p]))[rng.permutation(p)]
    return letras[base]

rng = np.random.default_rng(264)
print(cuadrado_latino_aleatorio(5, rng))
```

Este procedimiento parte siempre del cuadrado cíclico, así que solo alcanza los cuadrados que se obtienen de él permutando renglones, columnas y símbolos, y no todos los cuadrados latinos de orden \\(p\\) (Sección 3.2.2). Para los fines del curso es suficiente; para orden 4 se puede partir de uno de los cuatro cuadrados estándar elegido al azar.

## 3.4.5 Práctica de laboratorio

1. Repitan el experimento de la práctica 2.7 identificando una fuente de variación que puedan bloquear (día, persona que mide, lote de material).
2. Diseñen un DBCA con al menos cuatro bloques y aleatoricen dentro de cada bloque.
3. Analicen los datos como DBCA y como DCA, calculen la eficiencia relativa y discutan si el bloqueo valió la pena.
4. Revisen la aditividad con la gráfica de perfiles y los supuestos con las gráficas de residuos.
