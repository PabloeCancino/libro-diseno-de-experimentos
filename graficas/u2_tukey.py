"""Figura 2.2. Agrupación de Tukey del Ejemplo 2.1: medias sobre una recta, la escala del HSD
y una barra bajo los métodos que no difieren.

(No dibuja los intervalos simultáneos: construirlos es la Actividad 2.2.)

Datos: datos/u2_deshidratado_mango.csv
Salida: src/img/unidad2/tukey-agrupacion.svg
"""

import numpy as np
import pandas as pd
from scipy import stats

from estilo import CATEGORICOS, DATOS, METODOS, NOMBRES_METODOS, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u2_deshidratado_mango.csv")
medias = datos.groupby("metodo")["humedad"].mean()
n = datos.groupby("metodo").size().iloc[0]
k, N = medias.size, len(datos)
cme = ((datos["humedad"] - datos.groupby("metodo")["humedad"].transform("mean")) ** 2).sum() / (N - k)
hsd = stats.studentized_range.ppf(0.95, k, N - k) * np.sqrt(cme / n)

orden = medias.sort_values()
# Grupos homogéneos: conjuntos maximales de medias consecutivas con rango <= HSD.
grupos = []
valores = orden.to_numpy()
for i in range(len(valores)):
    j = i
    while j + 1 < len(valores) and valores[j + 1] - valores[i] <= hsd:
        j += 1
    if not any(g[0] <= i and j <= g[1] for g in grupos):
        grupos.append((i, j))

color = dict(zip(METODOS, CATEGORICOS))
fig, ax = plt.subplots(figsize=(7.4, 2.9))
ax.axhline(0, color=TEXTO_2, lw=1.2, zorder=1)
for idx, (metodo, m) in enumerate(orden.items()):
    ax.scatter([m], [0], s=110, color=color[metodo], edgecolor="white", linewidth=1.5, zorder=3)
    # Túnel y convección están a 0.2 de distancia: sus rótulos se abren hacia los lados.
    ha, dx = {"Tunel": ("right", 0.04), "Conveccion": ("left", -0.04)}.get(metodo, ("center", 0))
    ax.text(m - dx, 0.22, f"{NOMBRES_METODOS[metodo]}\n{m:.3f}", ha=ha, va="bottom",
            fontsize=10, color=TEXTO, multialignment=ha)
letras = "abcd"
for g, (i, j) in enumerate(grupos):
    x0, x1 = valores[i], valores[j]
    if i == j:
        ax.text(x0, -0.38, letras[g], ha="center", va="top", fontsize=11, style="italic",
                color=TEXTO)
    else:
        ax.hlines(-0.28, x0 - 0.06, x1 + 0.06, color=TEXTO, lw=3.5)
        ax.text((x0 + x1) / 2, -0.38, letras[g], ha="center", va="top", fontsize=11,
                style="italic", color=TEXTO)

# Escala del HSD, para comparar a ojo con las distancias entre medias.
x0 = 13.0
ax.hlines(-0.95, x0, x0 + hsd, color=TEXTO_2, lw=2)
ax.vlines([x0, x0 + hsd], -1.02, -0.88, color=TEXTO_2, lw=2)
ax.text(x0 + hsd + 0.1, -0.95, f"HSD = {hsd:.3f}", ha="left", va="center", fontsize=9.5,
        color=TEXTO_2)

ax.set_xlim(9.7, 15.3)
ax.set_ylim(-1.2, 0.9)
ax.set_yticks([])
for lado in ("left",):
    ax.spines[lado].set_visible(False)
ax.set_xlabel("Humedad residual media (%)")

guardar(fig, 2, "tukey-agrupacion")
print(f"HSD={hsd:.3f} grupos={grupos}")
