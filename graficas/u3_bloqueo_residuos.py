"""Figura 3.1. Residuos del Ejemplo 3.1 analizado como DCA y como DBCA.

Como DCA el residuo es y − Ȳᵢ·; como DBCA, y − Ȳᵢ· − Ȳ·ⱼ + Ȳ··.
El color identifica el lote, para ver qué parte del error se lleva el bloqueo.

Datos: datos/u3_mango_lotes.csv
Salida: src/img/unidad3/bloqueo-residuos.svg
"""

import numpy as np
import pandas as pd

from estilo import CATEGORICOS, DATOS, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u3_mango_lotes.csv")
y = datos["humedad"]
media_met = y.groupby(datos["metodo"]).transform("mean")
media_lote = y.groupby(datos["lote"]).transform("mean")
e_dca = y - media_met
e_dbca = y - media_met - media_lote + y.mean()
k, b = datos["metodo"].nunique(), datos["lote"].nunique()
cme_dca = (e_dca**2).sum() / (k * b - k)
cme_dbca = (e_dbca**2).sum() / ((k - 1) * (b - 1))

fig, ax = plt.subplots(figsize=(7.0, 4.2))
ax.axhline(0, color=TEXTO_2, lw=1)
lotes = sorted(datos["lote"].unique())
for x0, e, nombre, cme in [(0, e_dca, "Como DCA", cme_dca), (1, e_dbca, "DBCA", cme_dbca)]:
    for j, lote in enumerate(lotes):
        sel = datos["lote"] == lote
        x = x0 + (j - 2) * 0.09 + np.linspace(-0.025, 0.025, sel.sum())
        ax.scatter(x, e[sel], s=40, color=CATEGORICOS[j], edgecolor="white", linewidth=1.1,
                   zorder=3, label=f"Lote {lote}" if x0 == 0 else None)
    ax.text(x0, 1.28, f"{nombre}\nCMₑ = {cme:.4f}", ha="center", va="bottom", fontsize=10,
            color=TEXTO)
ax.set_xticks([])
ax.set_xlim(-0.5, 1.5)
ax.set_ylim(-1.35, 1.65)
ax.set_ylabel("Residuo (puntos de humedad)")
ax.spines["bottom"].set_visible(False)
ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), handletextpad=0.3)

guardar(fig, 3, "bloqueo-residuos")
print(f"CME DCA={cme_dca:.4f}  DBCA={cme_dbca:.4f}")
