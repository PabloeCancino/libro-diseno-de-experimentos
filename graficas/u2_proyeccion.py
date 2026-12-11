"""Figura 2.6. El ANOVA como proyección ortogonal, con los números del Ejemplo 2.4.

Esquema: el vector centrado Y − Ȳ··1 se descompone en su proyección sobre el
subespacio de los tratamientos (ortogonal a 1) y el residuo, perpendicular a él.
Las longitudes del dibujo respetan las normas: 6, √6 y √42.

Salida: src/img/unidad2/anova-proyeccion.svg
"""

import numpy as np
from matplotlib.patches import Polygon

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

Y = np.array([2, 4, 5, 7, 8, 10], dtype=float)
grupos = np.repeat([0, 1, 2], 2)
medias = np.array([Y[grupos == g].mean() for g in range(3)])[grupos]
trat = medias - Y.mean()
resid = Y - medias
sc_trat, sc_e = trat @ trat, resid @ resid
assert abs(trat @ resid) < 1e-12

# Plano dibujado en perspectiva; la dirección horizontal del plano es la de (P − P₁)Y.
origen = np.array([0.0, 0.0])
u = np.array([1.0, 0.0])  # dirección de la proyección, sobre el plano
h = np.sqrt(sc_trat)  # 6
r = np.sqrt(sc_e)  # √6
pie = origen + h * u
punta = pie + np.array([0.0, r])

fig, ax = plt.subplots(figsize=(7.4, 4.2))
plano = Polygon([(-1.3, -1.1), (7.6, -1.1), (9.4, 1.0), (0.5, 1.0)], closed=True,
                facecolor="#eef5fe", edgecolor=TEXTO_2, lw=1)
ax.add_patch(plano)
ax.text(7.6, -1.22, "subespacio de los tratamientos (ortogonal a 1, dimensión k − 1 = 2)",
        ha="right", va="top", fontsize=9, color=TEXTO_2)

flecha = dict(arrowstyle="-|>", lw=2, shrinkA=0, shrinkB=0, mutation_scale=16)
ax.annotate("", xy=pie, xytext=origen, arrowprops=dict(color=AZUL, **flecha))
ax.annotate("", xy=punta, xytext=pie, arrowprops=dict(color=NARANJA, **flecha))
ax.annotate("", xy=punta, xytext=origen, arrowprops=dict(color=TEXTO, **flecha))

# Marca de ángulo recto en el pie de la perpendicular.
c = 0.28
ax.plot([pie[0] - c, pie[0] - c, pie[0]], [0, c, c], color=TEXTO, lw=1)

ax.scatter([0], [0], s=22, color=TEXTO, zorder=5)
ax.text(-0.15, -0.12, "0", ha="right", va="top", fontsize=10, color=TEXTO)
ax.text(h / 2, -0.18, f"(P − P₁)Y = (−3, −3, 0, 0, 3, 3)ᵀ\n‖·‖² = SC de tratamientos = {sc_trat:.0f}",
        ha="center", va="top", fontsize=9.5, color=TEXTO)
ax.text(pie[0] + 0.18, r / 2, f"(I − P)Y = (−1, 1, −1, 1, −1, 1)ᵀ\n‖·‖² = SC del error = {sc_e:.0f}",
        ha="left", va="center", fontsize=9.5, color=TEXTO)
ax.text(h / 2 - 0.35, r / 2 + 0.35, f"Y − Ȳ··1\n‖·‖² = SC total = {sc_trat + sc_e:.0f}",
        ha="right", va="bottom", fontsize=9.5, color=TEXTO, rotation=0)

ax.set_xlim(-1.6, 10.6)
ax.set_ylim(-1.75, 3.0)
ax.set_aspect("equal")
ax.axis("off")

guardar(fig, 2, "anova-proyeccion")
