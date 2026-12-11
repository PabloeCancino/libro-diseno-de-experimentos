"""Figura 2.5. Potencia de la prueba F contra el número de réplicas (Ejemplo 2.3).

k = 4, sigma^2 = 0.35, D = 1, alpha = 0.05, configuración menos favorable.
Salida: src/img/unidad2/potencia-replicas.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

k, sigma2, D, alpha = 4, 0.35, 1.0, 0.05
ns = np.arange(2, 16)
potencia = []
for n in ns:
    lam = n * D**2 / (2 * sigma2)
    gl = k * (n - 1)
    potencia.append(stats.ncf.sf(stats.f.ppf(1 - alpha, k - 1, gl), k - 1, gl, lam))
potencia = np.array(potencia)

fig, ax = plt.subplots(figsize=(6.8, 4.0))
ax.axhline(0.80, color=TEXTO_2, lw=1, ls=(0, (5, 4)))
ax.text(2.1, 0.815, "potencia deseada: 0.80", fontsize=9.5, color=TEXTO_2, va="bottom")
ax.plot(ns, potencia, color=AZUL, lw=1.6, zorder=2)
ax.scatter(ns, potencia, s=34, color=AZUL, edgecolor="white", linewidth=1.1, zorder=3)
for n, texto, color, pos in [(6, "experimento original", NARANJA, (7.3, 0.36)),
                             (9, "mínimo que basta", AZUL, (11.0, 0.62))]:
    p = potencia[ns == n][0]
    ax.scatter([n], [p], s=90, facecolor="white", edgecolor=color, linewidth=2, zorder=4)
    ax.annotate(f"n = {n}: {p:.3f}\n{texto}", xy=(n, p), xytext=pos,
                ha="left", fontsize=9.5, color=TEXTO,
                arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
ax.set_xticks(ns)
ax.set_xlim(1.5, 15.5)
ax.set_ylim(0, 1.02)
ax.set_xlabel("Réplicas por método, n")
ax.set_ylabel("Potencia 1 − β")
ax.yaxis.grid(True)
ax.set_axisbelow(True)

guardar(fig, 2, "potencia-replicas")
print(dict(zip(ns.tolist(), np.round(potencia, 3).tolist())))
