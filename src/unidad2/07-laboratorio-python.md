# 2.7 Laboratorio: ANOVA de un factor con Python

Este laboratorio reproduce con Python todo el análisis del Ejemplo 2.1 (descripción de los datos, tabla de ANOVA, comparaciones múltiples, verificación de supuestos y cálculo del tamaño de muestra), la transformación del Ejemplo 2.2, la forma matricial de la Sección 2.5 y el modelo de efectos aleatorios del Ejemplo 2.5. Las bibliotecas necesarias se instalan con

```bash
python -m pip install -r codigo/requirements.txt
```

## 2.7.1 Lectura y descripción de los datos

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

## 2.7.2 Tabla de ANOVA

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

## 2.7.3 Comparaciones múltiples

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

## 2.7.4 Verificación de supuestos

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

## 2.7.5 Tamaño de muestra

```python
def potencia_anova(n, k, sigma2, D, alpha=0.05):
    lam = n * D**2 / (2 * sigma2)
    gl1, gl2 = k - 1, k * (n - 1)
    return st.ncf.sf(st.f.ppf(1 - alpha, gl1, gl2), gl1, gl2, lam)

for n in range(3, 13):
    print(n, round(potencia_anova(n, k=4, sigma2=0.35, D=1.0), 3))
```

## 2.7.6 Transformaciones y Box–Cox

Este apartado reproduce el Ejemplo 2.2.

```python
mohos = pd.read_csv("datos/u2_mohos_empaque.csv")
mohos["colonias"] = mohos["colonias"].astype(float)  # bartlett requiere float

resumen = mohos.groupby("empaque")["colonias"].agg(["mean", "std"])
alfa = np.polyfit(np.log(resumen["mean"]), np.log(resumen["std"]), 1)[0]
print(f"Pendiente log(s) vs log(media): {alfa:.3f}")

def diagnostico(y, nombre):
    datos = mohos.assign(z=y)
    ajuste = smf.ols("z ~ C(empaque)", data=datos).fit()
    grupos = [g["z"] for _, g in datos.groupby("empaque")]
    print(f"{nombre:>9}  Levene {st.levene(*grupos, center='mean').pvalue:.3f}"
          f"  Bartlett {st.bartlett(*grupos).pvalue:.3f}"
          f"  Shapiro {st.shapiro(ajuste.resid).pvalue:.3f}"
          f"  F {ajuste.fvalue:.1f}")

y = mohos["colonias"]
diagnostico(y, "original")
diagnostico(np.sqrt(y), "raiz")
diagnostico(np.log(y), "log")
```

El perfil de Box–Cox para el modelo de un factor. La función `scipy.stats.boxcox` estima \\(\lambda\\) sin tomar en cuenta los tratamientos, de modo que aquí se programa el perfil con la \\(SC\_E\\) del modelo, como en la Sección 2.3.7:

```python
media_geom = np.exp(np.log(y).mean())

def sce_boxcox(lam):
    if abs(lam) < 1e-9:
        z = media_geom * np.log(y)
    else:
        z = (y**lam - 1) / (lam * media_geom**(lam - 1))
    return smf.ols("z ~ C(empaque)", data=mohos.assign(z=z)).fit().ssr

lams = np.round(np.arange(-0.5, 1.51, 0.05), 2)
N = len(y)
perfil = np.array([-N / 2 * np.log(sce_boxcox(l) / N) for l in lams])
lam_hat = lams[perfil.argmax()]
dentro = lams[perfil >= perfil.max() - st.chi2.ppf(0.95, 1) / 2]
print(f"lambda = {lam_hat}, IC 95 % aprox. [{dentro.min()}, {dentro.max()}]")

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(lams, perfil)
ax.axhline(perfil.max() - st.chi2.ppf(0.95, 1) / 2, ls="--", color="gray")
ax.set_xlabel(r"$\lambda$")
ax.set_ylabel("Log-verosimilitud perfilada")
plt.tight_layout()
plt.show()
```

## 2.7.7 Efectos aleatorios

Este apartado reproduce el Ejemplo 2.5.

```python
brix = pd.read_csv("datos/u2_brix_lotes.csv")
a, n = brix["lote"].nunique(), brix.groupby("lote").size().iloc[0]

m_fijo = smf.ols("brix ~ C(lote)", data=brix).fit()
tabla = sm.stats.anova_lm(m_fijo, typ=2)
cm_lote = tabla.loc["C(lote)", "sum_sq"] / (a - 1)
cm_e = m_fijo.mse_resid
F0 = cm_lote / cm_e

s2_tau = max((cm_lote - cm_e) / n, 0.0)   # una estimación negativa se reporta como 0
rho = s2_tau / (s2_tau + cm_e)
gl1, gl2 = a - 1, a * (n - 1)
L = (F0 / st.f.ppf(0.975, gl1, gl2) - 1) / n
U = (F0 / st.f.ppf(0.025, gl1, gl2) - 1) / n
L, U = max(L, 0.0), max(U, 0.0)            # el cociente de varianzas no es negativo
print(f"F0 = {F0:.2f}, sigma2_tau = {s2_tau:.4f}, sigma2 = {cm_e:.4f}")
print(f"ICC = {rho:.3f}, IC 95 % [{L / (1 + L):.3f}, {U / (1 + U):.3f}]")
```

El mismo modelo ajustado por REML con `mixedlm`. La varianza del grupo (`Group Var`) es \\(\hat{\sigma}\_\tau^2\\) y la escala (`Scale`) es \\(\hat{\sigma}^2\\):

```python
mixto = smf.mixedlm("brix ~ 1", data=brix, groups=brix["lote"]).fit(reml=True)
print(mixto.summary())
print("sigma2_tau (REML):", round(float(mixto.cov_re.iloc[0, 0]), 4))
print("sigma2 (REML):", round(mixto.scale, 4))
```

## 2.7.8 El ANOVA en forma matricial

Este apartado reproduce la Sección 2.5 con `numpy`: construye la matriz de diseño del Ejemplo 2.1, los proyectores y las sumas de cuadrados como formas cuadráticas, y comprueba por simulación el Corolario 2.2.

```python
y = datos["humedad"].to_numpy()
X = pd.get_dummies(datos["metodo"]).to_numpy(dtype=float)   # N x k
N, k = X.shape

P = X @ np.linalg.inv(X.T @ X) @ X.T        # proyector sobre el espacio columna
P1 = np.full((N, N), 1 / N)                 # proyector sobre la recta de unos
I = np.eye(N)

for nombre, A in [("P1", P1), ("P - P1", P - P1), ("I - P", I - P)]:
    print(f"{nombre:>7}: simétrica {np.allclose(A, A.T)}, "
          f"idempotente {np.allclose(A @ A, A)}, traza {np.trace(A):.0f}")

sc_trat = y @ (P - P1) @ y
sc_e = y @ (I - P) @ y
print(f"SC_Trat = {sc_trat:.3f}, SC_E = {sc_e:.3f}")   # 59.818 y 6.607
```

La simulación genera muchos experimentos con las mismas \\(n\_i\\) bajo \\(H\_0\\) y bajo una alternativa, y compara la distribución empírica de \\(F\_0\\) con la \\(F\\) central y la \\(F\\) no central:

```python
rng = np.random.default_rng(264)
sigma, tau = 0.6, np.array([0.5, 0.0, 0.0, -0.5])
n_i = X.sum(axis=0)
lam = (n_i * tau**2).sum() / sigma**2

def f0_simulado(efectos, reps=20000):
    medias = X @ (12 + efectos)
    Y = medias + sigma * rng.standard_normal((reps, N))
    sct = np.einsum("ri,ij,rj->r", Y, P - P1, Y)
    sce = np.einsum("ri,ij,rj->r", Y, I - P, Y)
    return (sct / (k - 1)) / (sce / (N - k))

f_h0 = f0_simulado(np.zeros(k))
f_h1 = f0_simulado(tau)
crit = st.f.ppf(0.95, k - 1, N - k)
print(f"Bajo H0: P(F0 > crítico) = {(f_h0 > crit).mean():.3f} (teórico 0.05)")
print(f"Bajo H1: potencia simulada {(f_h1 > crit).mean():.3f}, "
      f"teórica {st.ncf.sf(crit, k - 1, N - k, lam):.3f}")
```

## 2.7.9 Práctica de laboratorio

1. Realicen en equipo el experimento planeado en la Actividad 1.3, con al menos tres tratamientos y cinco réplicas por tratamiento, aleatorizando el orden de las corridas con el código de la Sección 1.5.
2. Capturen los datos en un archivo CSV con las columnas `corrida`, `tratamiento` y `respuesta`.
3. Adapten el código de este laboratorio para obtener la tabla de ANOVA, las comparaciones de Tukey y las gráficas de residuos, incluida la de residuos contra el orden de las corridas.
4. Redacten un reporte de dos cuartillas con: objetivo, diseño, tabla de datos, tabla de ANOVA, verificación de supuestos, comparaciones múltiples y conclusión práctica.
5. Con el \\(CM\_E\\) obtenido, calculen cuántas réplicas habrían necesitado para detectar con potencia 0.80 una diferencia que consideren de importancia práctica.
6. Simule 1000 experimentos como el del Ejemplo 2.5 con \\(\sigma\_\tau^2 = 0.05\\) y \\(\sigma^2 = 0.17\\). ¿En qué proporción de ellos el estimador de ANOVA de \\(\sigma\_\tau^2\\) resulta negativo? ¿Qué estima REML en esos casos?
