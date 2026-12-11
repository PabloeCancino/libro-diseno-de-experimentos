"""Figura 2.4. Residuos estandarizados del Ejemplo 2.2 en la escala original y en la raíz cuadrada.

Datos: datos/u2_mohos_empaque.csv
Salida: src/img/unidad2/residuos-mohos-escalas.svg
"""

import numpy as np
import pandas as pd

from estilo import AZUL, DATOS, NARANJA, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u2_mohos_empaque.csv")
N, k = len(datos), datos["empaque"].nunique()

fig, ejes = plt.subplots(1, 2, figsize=(8.8, 3.8), sharey=True)
escalas = [("Escala original: y", datos["colonias"].astype(float), NARANJA),
           ("Raíz cuadrada: √y", np.sqrt(datos["colonias"]), AZUL)]
for ax, (titulo, y, color) in zip(ejes, escalas):
    ajustado = y.groupby(datos["empaque"]).transform("mean")
    e = y - ajustado
    d = e / np.sqrt((e**2).sum() / (N - k))
    ax.axhline(0, color=TEXTO_2, lw=1)
    for lim in (-2, 2):
        ax.axhline(lim, color=TEXTO_2, lw=0.9, ls=(0, (4, 3)))
    ax.scatter(ajustado, d, s=40, color=color, edgecolor="white", linewidth=1.1, zorder=3)
    # Rango de cada grupo, para que el embudo se lea sin contar puntos.
    for m, grupo in d.groupby(ajustado):
        ax.vlines(m, grupo.min(), grupo.max(), color=color, lw=1, alpha=0.5, zorder=2)
    ax.set_title(titulo, color=TEXTO)
    ax.set_xlabel("Valor ajustado (media del empaque)")
ejes[0].set_ylabel("Residuo estandarizado")
ejes[0].set_ylim(-3.1, 3.1)

fig.subplots_adjust(wspace=0.1)
guardar(fig, 2, "residuos-mohos-escalas")
