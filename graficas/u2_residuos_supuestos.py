"""Figura 2.3. Residuos del Ejemplo 2.1: contra valores ajustados y gráfica Q-Q.

Datos: datos/u2_deshidratado_mango.csv
Salida: src/img/unidad2/residuos-ejemplo-2-1.svg
"""

import numpy as np
import pandas as pd
from scipy import stats

from estilo import AZUL, DATOS, METODOS, NOMBRES_METODOS, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u2_deshidratado_mango.csv")
ajustado = datos.groupby("metodo")["humedad"].transform("mean")
residuo = datos["humedad"] - ajustado
N, k = len(datos), datos["metodo"].nunique()
cme = (residuo**2).sum() / (N - k)
s = np.sqrt(cme)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.8))

# Residuos contra ajustados: una banda horizontal de ancho parejo.
for lim in (-2 * s, 2 * s):
    ax1.axhline(lim, color=TEXTO_2, lw=0.9, ls=(0, (4, 3)))
ax1.axhline(0, color=TEXTO_2, lw=1)
ax1.scatter(ajustado, residuo, s=40, color=AZUL, edgecolor="white", linewidth=1.1, zorder=3)
medias = {m: ajustado[datos["metodo"] == m].iloc[0] for m in METODOS}
rotulos = [(medias["Infrarrojo"], "Infrarrojo"),
           ((medias["Tunel"] + medias["Conveccion"]) / 2, "Túnel y\nconvección"),
           (medias["Solar"], "Solar")]
for x, texto in rotulos:
    ax1.text(x, 1.33, texto, ha="center", va="bottom", fontsize=9, color=TEXTO_2)
ax1.text(14.95, 2 * s, "+2√CMₑ", fontsize=9, color=TEXTO_2, va="bottom", ha="right")
ax1.text(14.95, -2 * s, "−2√CMₑ", fontsize=9, color=TEXTO_2, va="top", ha="right")
ax1.set_xlim(9.6, 15.1)
ax1.set_ylim(-1.45, 1.75)
ax1.set_xlabel("Valor ajustado Ȳᵢ· (%)")
ax1.set_ylabel("Residuo eᵢⱼ (%)")
ax1.set_title("Residuos contra ajustados", color=TEXTO)

# Gráfica Q-Q con la recta que seguirían los residuos si los errores son N(0, σ²), con σ² ≈ CME.
# Cada residuo resta la media de seis charolas, así que su desviación estándar es √((1 − 1/6)·CME).
s_res = np.sqrt((1 - 1 / 6) * cme)
orden = np.sort(residuo.to_numpy())
z = stats.norm.ppf((np.arange(1, N + 1) - 0.5) / N)
ax2.plot([-2.3, 2.3], [-2.3 * s_res, 2.3 * s_res], color=TEXTO_2, lw=1, ls=(0, (5, 4)))
ax2.scatter(z, orden, s=40, color=AZUL, edgecolor="white", linewidth=1.1, zorder=3)
ax2.set_xlabel("Cuantil normal estándar")
ax2.set_ylabel("Residuo ordenado (%)")
ax2.set_ylim(-1.45, 1.75)
ax2.set_title("Gráfica Q-Q de los residuos", color=TEXTO)

fig.subplots_adjust(wspace=0.32)
guardar(fig, 2, "residuos-ejemplo-2-1")
print(f"CME={cme:.4f} min={residuo.min():.3f} max={residuo.max():.3f}")
