# 2.5 Laboratorio: ANOVA de un factor con Python

Este laboratorio reproduce con Python todo el análisis del Ejemplo 2.1: descripción de los datos, tabla de ANOVA, comparaciones múltiples, verificación de supuestos y cálculo del tamaño de muestra. Las bibliotecas necesarias se instalan con

```bash
python -m pip install -r codigo/requirements.txt
```

## 2.5.1 Lectura y descripción de los datos

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as st
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd

datos = pd.read_csv("datos/u2_deshidratado_mango.csv")
orden = ["Solar", "Conveccion", "Tunel", "Infrarrojo"]
datos["metodo"] = pd.Categorical(datos["metodo"], categories=orden)
# Una etiqueta escrita distinto (por ejemplo "solar") se volvería NaN y la fila
# quedaría fuera del análisis sin aviso; por eso se verifica:
assert datos["metodo"].notna().all(), "Hay etiquetas de tratamiento fuera de 'orden'"

resumen = datos.groupby("metodo", observed=True)["humedad"].agg(
    n="count", total="sum", media="mean", desv_est="std")
print(resumen.round(3))
```

Antes de cualquier prueba conviene mirar los datos. Un diagrama de caja por tratamiento muestra a la vez la posición, la dispersión y los posibles datos atípicos:

```python
fig, ax = plt.subplots(figsize=(6, 4))
datos.boxplot(column="humedad", by="metodo", ax=ax, grid=False)
ax.set_xlabel("Método de deshidratado")
ax.set_ylabel("Humedad residual (%)")
ax.set_title("")
fig.suptitle("")
plt.tight_layout()
plt.show()
```

## 2.5.2 Tabla de ANOVA

`statsmodels` ajusta el modelo \\(Y\_{ij} = \mu + \tau\_i + \varepsilon\_{ij}\\) con la sintaxis de fórmulas. `C(metodo)` indica que `metodo` es un factor categórico.

```python
modelo = smf.ols("humedad ~ C(metodo)", data=datos).fit()
tabla = sm.stats.anova_lm(modelo, typ=2)
tabla["CM"] = tabla["sum_sq"] / tabla["df"]
print(tabla.round(4))
```

La salida reproduce la tabla del Ejemplo 2.1: \\(SC\_{Trat} = 59.818\\) con 3 gl, \\(SC\_E = 6.607\\) con 20 gl, \\(F\_0 = 60.36\\) y valor \\(p \approx 3.3 \times 10^{-10}\\). Para comparar, la función `scipy.stats.f_oneway` da el mismo estadístico con menos detalle:

```python
grupos = [g["humedad"].values for _, g in datos.groupby("metodo", observed=True)]
print(st.f_oneway(*grupos))
```

## 2.5.3 Comparaciones múltiples

```python
tukey = pairwise_tukeyhsd(endog=datos["humedad"], groups=datos["metodo"], alpha=0.05)
print(tukey.summary())
tukey.plot_simultaneous(xlabel="Humedad residual (%)")
plt.show()
```

La gráfica de intervalos simultáneos muestra que solo los intervalos de convección y túnel se traslapan. Para la prueba de Dunnett con el secado solar como control:

```python
control = datos.loc[datos["metodo"] == "Solar", "humedad"]
otros = [datos.loc[datos["metodo"] == m, "humedad"] for m in orden[1:]]
dunnett = st.dunnett(*otros, control=control)
print(dunnett.pvalue)
print(dunnett.confidence_interval())
```

## 2.5.4 Verificación de supuestos

```python
datos["ajustado"] = modelo.fittedvalues
datos["residuo"] = modelo.resid
cme = modelo.mse_resid
n_i = datos.groupby("metodo", observed=True)["humedad"].transform("count")
datos["res_stud"] = datos["residuo"] / np.sqrt(cme * (1 - 1 / n_i))
print("Residuos estudentizados en [", datos["res_stud"].min().round(2), ",",
      datos["res_stud"].max().round(2), "]")

fig, ejes = plt.subplots(1, 3, figsize=(13, 4))
sm.qqplot(datos["residuo"], line="s", ax=ejes[0])
ejes[0].set_title("Gráfica Q-Q de residuos")
ejes[1].scatter(datos["ajustado"], datos["residuo"])
ejes[1].axhline(0, color="gray", linestyle="--")
ejes[1].set_xlabel("Valor ajustado")
ejes[1].set_ylabel("Residuo")
ejes[1].set_title("Residuos contra ajustados")
por_orden = datos.sort_values("corrida")
ejes[2].plot(por_orden["corrida"], por_orden["residuo"], marker="o")
ejes[2].axhline(0, color="gray", linestyle="--")
ejes[2].set_xlabel("Orden de la corrida")
ejes[2].set_title("Residuos contra orden")
plt.tight_layout()
plt.show()

print("Shapiro-Wilk:", st.shapiro(datos["residuo"]))
print("Bartlett:    ", st.bartlett(*grupos))
print("Levene:      ", st.levene(*grupos, center="mean"))
print("Kruskal-Wallis:", st.kruskal(*grupos))
```

La columna `corrida` del archivo registra el orden aleatorio en que se procesaron las charolas; la tercera gráfica la usa para revisar la independencia. Las filas del archivo están agrupadas por método, por lo que graficar contra el número de fila no tendría sentido.

## 2.5.5 Tamaño de muestra

```python
def potencia_anova(n, k, sigma2, D, alpha=0.05):
    lam = n * D**2 / (2 * sigma2)
    gl1, gl2 = k - 1, k * (n - 1)
    return st.ncf.sf(st.f.ppf(1 - alpha, gl1, gl2), gl1, gl2, lam)

for n in range(3, 13):
    print(n, round(potencia_anova(n, k=4, sigma2=0.35, D=1.0), 3))
```

## 2.5.6 Práctica de laboratorio

1. Realicen en equipo el experimento planeado en la Actividad 1.3, con al menos tres tratamientos y cinco réplicas por tratamiento, aleatorizando el orden de las corridas con el código de la Sección 1.5.
2. Capturen los datos en un archivo CSV con las columnas `corrida`, `tratamiento` y `respuesta`.
3. Adapten el código de este laboratorio para obtener la tabla de ANOVA, las comparaciones de Tukey y las gráficas de residuos, incluida la de residuos contra el orden de las corridas.
4. Redacten un reporte de dos cuartillas con: objetivo, diseño, tabla de datos, tabla de ANOVA, verificación de supuestos, comparaciones múltiples y conclusión práctica.
5. Con el \\(CM\_E\\) obtenido, calculen cuántas réplicas habrían necesitado para detectar con potencia 0.80 una diferencia que consideren de importancia práctica.
