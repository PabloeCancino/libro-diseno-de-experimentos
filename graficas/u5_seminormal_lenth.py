"""Figura 5.1. Gráfica seminormal de los efectos del Ejemplo 5.1 con los márgenes de Lenth.

Datos: datos/u5_secado_2k.csv
Salida: src/img/unidad5/seminormal-lenth.svg
"""

from itertools import combinations

import numpy as np
import pandas as pd
from scipy import stats

from estilo import AZUL, DATOS, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u5_secado_2k.csv").sort_values("corrida_std")
y = datos["tiempo"].to_numpy()
codif = {
    "A": np.where(datos["temperatura"] == datos["temperatura"].max(), 1, -1),
    "B": np.where(datos["aire"] == datos["aire"].max(), 1, -1),
    "C": np.where(datos["grosor"] == datos["grosor"].max(), 1, -1),
    "D": np.where(datos["pretratamiento"] == "Sin", -1, 1),
}

efectos = {}
for r in range(1, 5):
    for letras in combinations("ABCD", r):
        columna = np.prod([codif[l] for l in letras], axis=0)
        efectos["".join(letras)] = columna @ y / 8

m = len(efectos)
abs_ef = {k: abs(v) for k, v in efectos.items()}
s0 = 1.5 * np.median(list(abs_ef.values()))
pse = 1.5 * np.median([v for v in abs_ef.values() if v < 2.5 * s0])
d = m / 3
me = stats.t.ppf(0.975, d) * pse
gamma = (1 - 0.95 ** (1 / m)) / 2
sme = stats.t.ppf(1 - gamma, d) * pse

ordenados = sorted(abs_ef.items(), key=lambda kv: kv[1])
cuantiles = stats.halfnorm.ppf((np.arange(1, m + 1) - 0.5) / m)
valores = np.array([v for _, v in ordenados])
activos = [v > me for v in valores]

fig, ax = plt.subplots(figsize=(7.0, 4.4))
xmax = 2.75
# Recta de referencia de los efectos nulos: |efecto| = PSE · cuantil.
ax.plot([0, xmax], [0, xmax / pse], color=TEXTO_2, lw=1, ls=(0, (5, 4)), zorder=1)
for limite, nombre in [(me, "ME"), (sme, "SME")]:
    ax.axvline(limite, color=TEXTO_2, lw=1, zorder=1)
    ax.text(limite + 0.03, 2.33, f"{nombre} = {limite:.3f}", fontsize=9, color=TEXTO_2,
            ha="left", va="top", rotation=90)

ax.scatter(valores[~np.array(activos)], cuantiles[~np.array(activos)], s=40,
           facecolor="white", edgecolor=TEXTO_2, linewidth=1.3, zorder=3)
ax.scatter(valores[activos], cuantiles[activos], s=58, color=AZUL, edgecolor="white",
           linewidth=1.3, zorder=4)
for (nombre, valor), q, activo in zip(ordenados, cuantiles, activos):
    if activo:
        ax.text(valor + 0.05, q, f"{nombre} ({efectos[nombre]:+.3f})".replace("-", "−"), va="center",
                ha="left", fontsize=10, color=TEXTO)

ax.annotate("11 efectos pequeños: ruido", xy=(0.11, 0.98), xytext=(0.5, 0.98), fontsize=9.5,
            color=TEXTO_2, ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=TEXTO_2, lw=1),
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"))
ax.set_xlim(0, xmax)
ax.set_ylim(0, 2.4)
ax.set_xlabel("Valor absoluto del efecto estimado (h)")
ax.set_ylabel("Cuantil seminormal")

guardar(fig, 5, "seminormal-lenth")
print(f"s0={s0:.4f} PSE={pse:.4f} ME={me:.3f} SME={sme:.3f}")
print({k: round(v, 3) for k, v in efectos.items()})
