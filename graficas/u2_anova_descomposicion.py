"""Figura 2.1. Descomposición de la variabilidad en el Ejemplo 2.1.

Datos: datos/u2_deshidratado_mango.csv
Salida: src/img/unidad2/anova-descomposicion.svg
"""

import numpy as np
import pandas as pd

from estilo import CATEGORICOS, DATOS, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u2_deshidratado_mango.csv")
orden = ["Solar", "Conveccion", "Tunel", "Infrarrojo"]
nombres = {"Solar": "Solar", "Conveccion": "Convección", "Tunel": "Túnel", "Infrarrojo": "Infrarrojo"}
media_global = datos["humedad"].mean()

fig, ax = plt.subplots(figsize=(7.2, 4.4))
ax.axhline(media_global, color=TEXTO_2, lw=1.2, ls=(0, (5, 4)), zorder=1)
ax.text(4.1, media_global + 0.08, f"Ȳ·· = {media_global:.3f}",
        va="bottom", ha="right", color=TEXTO, fontsize=10)

# Desplazamiento horizontal fijo (sin azar) para separar los puntos de cada grupo.
desplaz = np.linspace(-0.22, 0.22, 6)
destacado = None
for i, metodo in enumerate(orden):
    y = datos.loc[datos["metodo"] == metodo, "humedad"].to_numpy()
    media = y.mean()
    color = CATEGORICOS[i]
    ax.scatter(i + desplaz, y, s=46, color=color, edgecolor="white", linewidth=1.2, zorder=3)
    ax.hlines(media, i - 0.32, i + 0.32, color=TEXTO, lw=2, zorder=4)
    ax.text(i + 0.36, media, "Ȳ" + "₁₂₃₄"[i] + "·", va="center", ha="left",
            color=TEXTO, fontsize=10)
    if metodo == "Solar":
        j = int(np.argmax(y))
        destacado = (i + desplaz[j], y[j], media)

# Una observación descompuesta: desviación total = entre tratamientos + dentro.
x0, y0, m0 = destacado
xa = x0 - 0.42
ax.annotate("", xy=(xa, m0), xytext=(xa, media_global),
            arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.4, shrinkA=0, shrinkB=0))
ax.annotate("", xy=(xa, y0), xytext=(xa, m0),
            arrowprops=dict(arrowstyle="-|>", color=TEXTO_2, lw=1.4, shrinkA=0, shrinkB=0))
ax.hlines(y0, xa, x0, color=TEXTO_2, lw=0.8, ls=":")
ax.text(xa - 0.05, (media_global + m0) / 2, "entre\ntratamientos", ha="right", va="center",
        fontsize=9.5, color=TEXTO)
ax.text(xa - 0.05, (m0 + y0) / 2, "dentro", ha="right", va="center", fontsize=9.5, color=TEXTO_2)

ax.set_xticks(range(len(orden)), [nombres[m] for m in orden])
ax.set_xlim(-0.95, 4.15)
ax.set_ylabel("Humedad residual (%)")
ax.yaxis.grid(True)
ax.set_axisbelow(True)
ax.tick_params(axis="x", length=0)

guardar(fig, 2, "anova-descomposicion")
