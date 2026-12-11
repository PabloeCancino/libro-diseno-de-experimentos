"""Figura 4.1. Gráfica de interacción del Ejemplo 4.1.

Las medias del Ejemplo 4.1 son las cuatro esquinas (55 y 75 °C con 3 y 5 mm)
del factorial del Ejemplo 4.3, así que se leen del mismo archivo.

Datos: datos/u4_vitc_temp_grosor.csv
Salida: src/img/unidad4/interaccion-vitc.svg
"""

import pandas as pd

from estilo import AZUL, DATOS, NARANJA, TEXTO, guardar, plt

datos = pd.read_csv(DATOS / "u4_vitc_temp_grosor.csv")
medias = (
    datos[datos["temperatura"].isin([55, 75])]
    .groupby(["grosor", "temperatura"])["vitc"].mean().round(1)
)

fig, ax = plt.subplots(figsize=(6.0, 4.2))
for grosor, color, marca in [(3, AZUL, "o"), (5, NARANJA, "s")]:
    y = medias.loc[grosor]
    ax.plot([0, 1], y.values, color=color, marker=marca, markersize=8,
            markeredgecolor="white", markeredgewidth=1.4)
    for x, valor in zip([0, 1], y.values):
        ax.text(x + (-0.06 if x == 0 else 0.06), valor, f"{valor:.1f}",
                ha="right" if x == 0 else "left", va="center", fontsize=10, color=TEXTO)
    ax.text(1.22, y.values[1], f"{grosor} mm", ha="left", va="center", fontsize=10.5,
            color=TEXTO, fontweight="bold")

ax.set_xticks([0, 1], ["55 °C", "75 °C"])
ax.set_xlim(-0.35, 1.5)
ax.set_xlabel("Temperatura del aire")
ax.set_ylabel("Retención de vitamina C (%)")
ax.yaxis.grid(True)
ax.set_axisbelow(True)
ax.tick_params(axis="x", length=0)

guardar(fig, 4, "interaccion-vitc")
