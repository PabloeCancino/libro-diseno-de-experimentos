# 5.4 Laboratorio: cribado de factores y superficie de respuesta con Python

Este laboratorio reproduce los Ejemplos 5.1 a 5.4. Para el cribado no se necesita ninguna biblioteca especializada: la matriz de diseño se construye con `itertools` y los efectos se calculan como contrastes. La superficie de respuesta se ajusta con `statsmodels` y se analiza con el álgebra lineal de `numpy`.

## 5.4.1 El factorial \\(2^4\\) sin réplicas

```python
import itertools
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as st
import statsmodels.api as sm
import statsmodels.formula.api as smf

datos = pd.read_csv("datos/u5_secado_2k.csv").sort_values("corrida_std")
niveles = {"temperatura": {60, 70}, "aire": {1.0, 2.0},
           "grosor": {3, 5}, "pretratamiento": {"Sin", "Citrico"}}
for col, esperados in niveles.items():
    assert set(datos[col]) == esperados, f"niveles inesperados en {col}"
X = pd.DataFrame({
    "A": np.where(datos["temperatura"] == 70, 1, -1),
    "B": np.where(datos["aire"] == 2.0, 1, -1),
    "C": np.where(datos["grosor"] == 5, 1, -1),
    "D": np.where(datos["pretratamiento"] == "Citrico", 1, -1),
})
y = datos["tiempo"].to_numpy()

def efectos(X, y):
    """Estimaciones de todos los efectos de un factorial 2^k sin réplicas."""
    factores = list(X.columns)
    res = {}
    for r in range(1, len(factores) + 1):
        for combo in itertools.combinations(factores, r):
            columna = X[list(combo)].prod(axis=1).to_numpy()
            res["".join(combo)] = columna @ y / (len(y) / 2)
    return pd.Series(res)

ef = efectos(X, y)
print(ef.round(3))
```

## 5.4.2 Método de Lenth

```python
def lenth(ef, alfa=0.05):
    a = ef.abs().to_numpy()
    s0 = 1.5 * np.median(a)
    if s0 == 0:
        raise ValueError("la mitad o más de los efectos valen cero; el método no aplica")
    pse = 1.5 * np.median(a[a < 2.5 * s0])
    m = len(a)
    d = m / 3
    me = st.t.ppf(1 - alfa / 2, d) * pse
    gamma = (1 - (1 - alfa) ** (1 / m)) / 2
    sme = st.t.ppf(1 - gamma, d) * pse
    return pse, me, sme

pse, me, sme = lenth(ef)
print(f"PSE = {pse:.3f}, ME = {me:.3f}, SME = {sme:.3f}")
print("Activos:", list(ef[ef.abs() > me].index))
```

## 5.4.3 Gráfica seminormal

```python
orden = ef.abs().sort_values()
m = len(orden)
cuantiles = st.halfnorm.ppf((np.arange(1, m + 1) - 0.5) / m)

fig, ax = plt.subplots(figsize=(6, 4))
ax.scatter(cuantiles, orden.to_numpy())
for q, (nombre, valor) in zip(cuantiles, orden.items()):
    if valor > me:
        ax.annotate(nombre, (q, valor), textcoords="offset points", xytext=(5, 0))
ax.axhline(me, ls="--", color="gray", label="ME de Lenth")
ax.set_xlabel("Cuantil seminormal")
ax.set_ylabel("|efecto|")
ax.legend()
plt.tight_layout()
plt.show()
```

## 5.4.4 Modelo reducido

Se ajusta el modelo con los efectos activos. Los coeficientes son la mitad de los efectos:

```python
df = X.assign(tiempo=y)
reducido = smf.ols("tiempo ~ A + B + C + A:C", data=df).fit()
print(reducido.params.round(4))
print(sm.stats.anova_lm(reducido, typ=2).round(4))

# Predicción en la combinación más rápida
nuevo = pd.DataFrame({"A": [1], "B": [1], "C": [-1]})
print("Predicción:", reducido.predict(nuevo).round(2).iloc[0])
```

## 5.4.5 Fracciones y alias

Para construir una fracción se escribe el factorial completo en los factores básicos y se calculan los demás con los generadores:

```python
def fraccion(basicos, generadores):
    """basicos: lista de letras; generadores: dict letra -> palabra."""
    filas = itertools.product([-1, 1], repeat=len(basicos))
    D = pd.DataFrame(list(filas), columns=basicos[::-1])[basicos]
    for letra, palabra in generadores.items():
        D[letra] = D[list(palabra)].prod(axis=1)
    return D

print(fraccion(list("ABC"), {"D": "ABC"}))
```

El producto de palabras con eliminación de letras repetidas es la diferencia simétrica de conjuntos. Con ella se obtiene la relación definidora y la estructura de alias:

```python
def producto(p, q):
    return "".join(sorted(set(p) ^ set(q)))

def relacion_definidora(generadores):
    palabras = [letra + palabra for letra, palabra in generadores.items()]
    rel = set()
    for r in range(1, len(palabras) + 1):
        for combo in itertools.combinations(palabras, r):
            w = ""
            for p in combo:
                w = producto(w, p)
            rel.add(w)
    return sorted(rel, key=lambda w: (len(w), w))

gen = {"E": "ABC", "F": "BCD"}
rel = relacion_definidora(gen)
print("I =", " = ".join(rel), "  resolución", min(len(w) for w in rel))
for efecto in ["A", "B", "AB", "AE"]:
    alias = sorted((producto(efecto, w) for w in rel), key=len)
    print(efecto, "=", " = ".join(alias))
```

Finalmente, se analiza la fracción un medio del Ejemplo 5.2 con los datos del factorial completo:

```python
media = X.assign(tiempo=y)
media = media[media[["A", "B", "C", "D"]].prod(axis=1) == 1]
print(efectos(media[["A", "B", "C"]], media["tiempo"].to_numpy()).round(3))
```

Al usar solo \\(A\\), \\(B\\) y \\(C\\) como factores básicos, las siete estimaciones corresponden a las cadenas \\(A + BCD\\), \\(B + ACD\\), \\(AB + CD\\), \\(C + ABD\\), \\(AC + BD\\), \\(BC + AD\\) y \\(ABC + D\\).

## 5.4.6 Superficie de respuesta

Este apartado reproduce el Ejemplo 5.4: la prueba de curvatura de la primera etapa, el ajuste del modelo de segundo orden con su prueba de falta de ajuste y el análisis canónico.

```python
import statsmodels.formula.api as smf
import statsmodels.api as sm
import scipy.stats as st

ccd = pd.read_csv("datos/u5_ccd_aceptacion.csv")

# Primera etapa: factorial 2^2 con cinco puntos centrales
fact = ccd[(ccd["x1"].abs() == 1) & (ccd["x2"].abs() == 1)]
cent = ccd[(ccd["x1"] == 0) & (ccd["x2"] == 0)]
nF, nC = len(fact), len(cent)
yF, yC = fact["aceptacion"].mean(), cent["aceptacion"].mean()
cm_ep = cent["aceptacion"].var(ddof=1)
sc_curv = nF * nC * (yF - yC) ** 2 / (nF + nC)
print(f"SC_curv = {sc_curv:.3f}, F0 = {sc_curv / cm_ep:.1f}, "
      f"p = {st.f.sf(sc_curv / cm_ep, 1, nC - 1):.2g}")

# Segunda etapa: diseño central compuesto completo
modelo = smf.ols("aceptacion ~ x1 + x2 + I(x1**2) + I(x2**2) + x1:x2",
                 data=ccd).fit()
print(modelo.summary().tables[1])

# Falta de ajuste: error residual menos error puro
sc_ep = cm_ep * (nC - 1)
sc_fa = modelo.ssr - sc_ep
gl_fa = modelo.df_resid - (nC - 1)
F_fa = (sc_fa / gl_fa) / cm_ep
print(f"Falta de ajuste: F0 = {F_fa:.2f}, p = {st.f.sf(F_fa, gl_fa, nC - 1):.2f}")
```

El análisis canónico del Teorema 5.2:

```python
p = modelo.params
b = np.array([p["x1"], p["x2"]])
B = np.array([[p["I(x1 ** 2)"], p["x1:x2"] / 2],
              [p["x1:x2"] / 2, p["I(x2 ** 2)"]]])

xs = -0.5 * np.linalg.solve(B, b)
ys = p["Intercept"] + 0.5 * xs @ b
lam, M = np.linalg.eigh(B)
print("Punto estacionario (codificado):", xs.round(3))
print(f"Temperatura {65 + 5 * xs[0]:.1f} °C, grosor {4 + xs[1]:.2f} mm, "
      f"aceptación predicha {ys:.2f}")
print("Valores propios:", lam.round(3))
print("Vectores propios (columnas):\n", M.round(3))
```

La gráfica de contornos muestra el máximo y la cresta:

```python
g1, g2 = np.meshgrid(np.linspace(-1.6, 1.6, 101), np.linspace(-1.6, 1.6, 101))
malla = pd.DataFrame({"x1": g1.ravel(), "x2": g2.ravel()})
z = modelo.predict(malla).to_numpy().reshape(g1.shape)

fig, ax = plt.subplots(figsize=(5.5, 5))
cs = ax.contour(65 + 5 * g1, 4 + g2, z, levels=12)
ax.clabel(cs, fontsize=8)
ax.scatter(65 + 5 * ccd["x1"], 4 + ccd["x2"], color="black", s=15)
ax.plot(65 + 5 * xs[0], 4 + xs[1], "r*", ms=12)
ax.set_xlabel("Temperatura (°C)")
ax.set_ylabel("Grosor (mm)")
plt.tight_layout()
plt.show()
```

## 5.4.7 Práctica

1. Use la función `relacion_definidora` para verificar la resolución de cada diseño de la tabla de la Sección 5.2.4.
2. Con los datos del Ejemplo 5.1, analice la otra fracción un medio (\\(ABCD = -1\\)). Promedie sus estimaciones con las de la fracción del Ejemplo 5.2 y compruebe que recupera los efectos del factorial completo.
3. Simule un factorial \\(2^5\\) sin réplicas con tres efectos activos de tamaño \\(2\sigma\\) y el resto nulos. Repita 1000 veces y estime la probabilidad de que el método de Lenth detecte los tres efectos y la de que declare activo algún efecto nulo.
4. Con el modelo del Ejemplo 5.4, grafique la aceptación predicha a lo largo de la recta \\(\mathbf{x} = \mathbf{x}\_s + t\,\mathbf{m}\_2\\), donde \\(\mathbf{m}\_2\\) es el vector propio de \\(\lambda\_2\\), para \\(t \in [-1, 1]\\). Compare con la misma gráfica a lo largo de \\(\mathbf{m}\_1\\).
