# 4.8 Laboratorio: diseños factoriales con Python

Este laboratorio reproduce los Ejemplos 4.3, 4.4, 4.5 y 4.7. En `statsmodels`, la fórmula `A * B` equivale a `A + B + A:B`, es decir, a los efectos principales y su interacción.

## 4.8.1 Factorial de dos factores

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

## 4.8.2 Factorial \\(2^3\\)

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

## 4.8.3 Transformaciones y Box–Cox

```python
mohos = pd.read_csv("datos/u4_mohos_empaque.csv")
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

El perfil de Box–Cox para el modelo de un factor. La función `scipy.stats.boxcox` estima \\(\lambda\\) sin tomar en cuenta los tratamientos, de modo que aquí se programa el perfil con la \\(SC\_E\\) del modelo, como en la Sección 4.5.2:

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

## 4.8.4 Efectos aleatorios

```python
brix = pd.read_csv("datos/u4_brix_lotes.csv")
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

## 4.8.5 Práctica

1. Con los datos del Ejemplo 4.3, ajuste el modelo sin interacción (`vitc ~ C(temperatura) + C(grosor)`) y compare su \\(CM\_E\\) con el del modelo completo. Grafique los residuales del modelo aditivo contra los valores ajustados, distinguiendo los grosores con colores. ¿Qué patrón delata la interacción omitida?
2. En el Ejemplo 4.4, elimine del modelo las interacciones no significativas y vuelva a ajustarlo. ¿Cambian las conclusiones? ¿Cuántos grados de libertad gana el error?
3. Simule 1000 experimentos como el del Ejemplo 4.7 con \\(\sigma\_\tau^2 = 0.05\\) y \\(\sigma^2 = 0.17\\). ¿En qué proporción de ellos el estimador de ANOVA de \\(\sigma\_\tau^2\\) resulta negativo? ¿Qué estima REML en esos casos?
