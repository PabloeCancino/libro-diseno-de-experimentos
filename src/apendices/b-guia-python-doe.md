# Apéndice B. Guía rápida de Python para el diseño de experimentos

Este apéndice reúne en un solo lugar las instrucciones que se usan en los laboratorios del libro. Sirve como hoja de consulta; las explicaciones están en las secciones que se indican.

## B.1 Instalación y preparación

Las bibliotecas necesarias están en `codigo/requirements.txt`:

```bash
python -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install -r codigo/requirements.txt
```

Todos los laboratorios empiezan con las mismas importaciones:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as st
import statsmodels.api as sm
import statsmodels.formula.api as smf
```

Los archivos de datos están en `datos/` y se leen con rutas relativas a la raíz del repositorio. Si se trabaja en Google Colab, se suben los archivos o se leen directamente desde la dirección del repositorio en GitHub.

## B.2 Datos y aleatorización

| Tarea | Instrucción |
|---|---|
| Leer un CSV | `df = pd.read_csv("datos/archivo.csv")` |
| Ver las primeras filas | `df.head()` |
| Medias por grupo | `df.groupby("factor")["y"].agg(["mean", "std", "count"])` |
| Tabla de doble entrada | `df.pivot_table(index="A", columns="B", values="y", aggfunc="mean")` |
| Fijar el orden de los niveles | `df["A"] = pd.Categorical(df["A"], categories=[...])` |
| Generador aleatorio reproducible | `rng = np.random.default_rng(264)` |
| Orden aleatorio de \\(N\\) corridas | `rng.permutation(N) + 1` |
| Asignación aleatoria en un DCA | `rng.permutation(np.repeat(tratamientos, n))` |
| Aleatorizar dentro de cada bloque | `[rng.permutation(tratamientos) for _ in range(b)]` |

Fijar la semilla del generador permite que otra persona reproduzca exactamente la misma aleatorización (Sección 1.5).

## B.3 Fórmulas de los modelos

`statsmodels` describe los modelos con fórmulas al estilo de R. `C(x)` declara que `x` es categórico, lo cual es indispensable cuando los niveles son números (temperaturas, lotes, días): sin `C()`, la variable se trata como cuantitativa y se ajusta una recta.

| Diseño | Fórmula | Sección |
|---|---|---|
| Completamente al azar | `y ~ C(trat)` | 2.1 |
| Bloques completos al azar | `y ~ C(trat) + C(bloque)` | 3.1 |
| Cuadro latino | `y ~ C(trat) + C(renglon) + C(columna)` | 3.2 |
| Cuadro grecolatino | `y ~ C(trat) + C(renglon) + C(columna) + C(griega)` | 3.3 |
| Factorial de dos factores | `y ~ C(A) * C(B)` | 4.3 |
| Factorial sin interacción | `y ~ C(A) + C(B)` | 4.3 |
| Factorial de tres factores | `y ~ C(A) * C(B) * C(C)` | 4.4 |
| Solo interacciones dobles | `y ~ (C(A) + C(B) + C(C)) ** 2` | 4.4 |
| Factorial \\(2^k\\) codificado | `y ~ A * B * C` (columnas \\(\pm 1\\)) | 5.1 |
| Superficie de segundo orden | `y ~ x1 + x2 + I(x1**2) + I(x2**2) + x1:x2` | 5.3 |
| Efectos aleatorios | `smf.mixedlm("y ~ 1", df, groups=df["grupo"])` | 2.6 |

El operador `*` incluye los efectos principales y todas sus interacciones; `:` denota solo la interacción, y `** 2` limita el modelo a interacciones de segundo orden.

## B.4 Tabla de análisis de varianza

```python
modelo = smf.ols("y ~ C(A) * C(B)", data=df).fit()
tabla = sm.stats.anova_lm(modelo, typ=2)
print(tabla.round(4))

cm_e = modelo.mse_resid      # cuadrado medio del error
gl_e = modelo.df_resid       # grados de libertad del error
```

En un diseño balanceado las sumas de cuadrados de tipo I, II y III coinciden. Con datos desbalanceados conviene el tipo II (Sección 3.4.2). La columna `sum_sq` contiene las sumas de cuadrados; los cuadrados medios se obtienen dividiendo entre `df`.

## B.5 Comparaciones múltiples

| Método | Instrucción | Sección |
|---|---|---|
| Tukey (un factor) | `from statsmodels.stats.multicomp import pairwise_tukeyhsd`; `pairwise_tukeyhsd(df["y"], df["trat"])` | 2.2 |
| Tukey con otro modelo | `q = st.studentized_range.ppf(0.95, k, gl_e)`; `hsd = q * np.sqrt(cm_e / n)` | 3.4 |
| LSD de Fisher | `lsd = st.t.ppf(0.975, gl_e) * np.sqrt(2 * cm_e / n)` | 2.2 |
| Dunnett | `st.dunnett(*tratamientos, control=control)` | 2.2 |
| Bonferroni | dividir \\(\alpha\\) entre el número de comparaciones | 2.2 |

`pairwise_tukeyhsd` estima el error con un modelo de un solo factor. En diseños con bloques o con varios factores, el HSD se calcula a mano con el \\(CM\_E\\) del modelo correcto, como en los laboratorios 3.4 y 4.8.

## B.6 Verificación de supuestos

```python
res = modelo.resid
ajustados = modelo.fittedvalues
grupos = [g["y"].astype(float) for _, g in df.groupby("trat")]

st.shapiro(res)                       # normalidad
st.levene(*grupos, center="mean")     # varianza constante (Levene)
st.bartlett(*grupos)                  # varianza constante (Bartlett)
st.kruskal(*grupos)                   # alternativa no paramétrica

sm.qqplot(res, line="s")              # gráfica de probabilidad normal
plt.scatter(ajustados, res)           # residuos contra ajustados
```

`st.bartlett` falla con columnas de tipo entero; por eso se convierte con `astype(float)`. Los residuos estudentizados se obtienen con `modelo.get_influence().resid_studentized_internal` (Sección 2.3).

## B.7 Potencia y tamaño de muestra

```python
def potencia(k, n, sigma2, suma_tau2, alfa=0.05):
    gl1, gl2 = k - 1, k * (n - 1)
    lam = n * suma_tau2 / sigma2
    f_crit = st.f.ppf(1 - alfa, gl1, gl2)
    return st.ncf.sf(f_crit, gl1, gl2, lam)

for n in range(2, 15):
    print(n, round(potencia(4, n, 0.35, 0.5), 3))
```

El parámetro de no centralidad es \\(\lambda = n\sum\tau\_i^2/\sigma^2\\) (Teorema 2.6). Para la diferencia mínima \\(D\\) entre dos medias se usa \\(\sum\tau\_i^2 = D^2/2\\) (Proposición 2.7).

## B.8 Diseños de dos niveles

```python
import itertools

# Factorial 2^3 completo en orden estándar
D = pd.DataFrame(list(itertools.product([-1, 1], repeat=3)), columns=["C", "B", "A"])[["A", "B", "C"]]

# Fracción 2^(4-1) con D = ABC
D["D"] = D["A"] * D["B"] * D["C"]

# Efecto de una columna x con respuesta y (sin réplicas)
efecto = (x * y).sum() / (len(y) / 2)
```

Las funciones `efectos`, `lenth`, `fraccion` y `relacion_definidora` del laboratorio 5.4 cubren el análisis de factoriales sin réplicas y la estructura de alias.

## B.9 Errores frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| La tabla de ANOVA tiene 1 gl para un factor con varios niveles | El factor es numérico y no se declaró con `C()` | Escribir `C(factor)` en la fórmula |
| Aparece un nivel de más | Una etiqueta mal escrita en el CSV | Revisar `df["factor"].unique()` y validar con `assert` |
| `KeyError` al indexar medias | Los niveles se leyeron como texto o como número | Comparar `df["factor"].dtype` con el tipo usado |
| Grados de libertad del error iguales a cero | Una sola observación por celda en un modelo con interacción | Quitar la interacción o replicar (Sección 4.3.6) |
| `ValueError` en `bartlett` | Datos enteros | `astype(float)` |
| Resultados distintos en cada ejecución | No se fijó la semilla | `np.random.default_rng(semilla)` |
