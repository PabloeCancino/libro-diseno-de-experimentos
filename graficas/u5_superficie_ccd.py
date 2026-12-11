"""Figura 5.3. Contornos del modelo de segundo orden del Ejemplo 5.4.

Muestra el diseño central compuesto (factorial, axiales y centro), el punto
estacionario y la dirección de la cresta (vector propio de lambda_2).

Datos: datos/u5_ccd_aceptacion.csv
Salida: src/img/unidad5/superficie-ccd.svg
"""

import numpy as np
import pandas as pd

from estilo import AZUL, DATOS, NARANJA, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u5_ccd_aceptacion.csv")
x1, x2, y = datos["x1"].to_numpy(), datos["x2"].to_numpy(), datos["aceptacion"].to_numpy()

# Ajuste por mínimos cuadrados del modelo de segundo orden.
X = np.column_stack([np.ones_like(x1), x1, x2, x1**2, x2**2, x1 * x2])
beta, *_ = np.linalg.lstsq(X, y, rcond=None)
b0, b1, b2, b11, b22, b12 = beta
b = np.array([b1, b2])
B = np.array([[b11, b12 / 2], [b12 / 2, b22]])
xs = -0.5 * np.linalg.solve(B, b)
ys = b0 + 0.5 * xs @ b
lam, vec = np.linalg.eigh(B)  # orden ascendente: lam[0] = -0.681, lam[1] = -0.325
cresta = vec[:, 1] * np.sign(vec[0, 1])


def natural(c1, c2):
    return 65 + 5 * c1, 4 + 1 * c2


g1, g2 = np.meshgrid(np.linspace(-1.75, 1.75, 300), np.linspace(-1.75, 1.75, 300))
yhat = b0 + b1 * g1 + b2 * g2 + b11 * g1**2 + b22 * g2**2 + b12 * g1 * g2
T, G = natural(g1, g2)

fig, ax = plt.subplots(figsize=(6.6, 5.6))
niveles = [4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.25]
relleno = ax.contourf(T, G, yhat, levels=[3] + niveles + [7.6],
                      colors=["#ffffff", "#eef5fe", "#dcebfc", "#cce3fd", "#b6d5f8",
                              "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced"], zorder=0)
lineas = ax.contour(T, G, yhat, levels=niveles, colors=TEXTO_2, linewidths=0.8, zorder=1)
ax.clabel(lineas, fmt="%.2f", fontsize=8.5, colors=TEXTO, inline_spacing=4)

# Circunferencia de radio sqrt(2) que contiene las ocho corridas no centrales.
t = np.linspace(0, 2 * np.pi, 200)
ax.plot(*natural(np.sqrt(2) * np.cos(t), np.sqrt(2) * np.sin(t)), color=TEXTO_2, lw=0.8,
        ls=":", zorder=2)

# Dirección de la cresta por el punto estacionario.
extremos = np.array([xs - 1.6 * cresta, xs + 1.6 * cresta])
ax.plot(*natural(extremos[:, 0], extremos[:, 1]), color=NARANJA, lw=2, ls=(0, (6, 3)), zorder=3,
        label="Cresta (λ₂): la aceptación cae despacio")

fact = (np.abs(x1) == 1) & (np.abs(x2) == 1)
axial = (np.abs(x1) > 1.1) | (np.abs(x2) > 1.1)
centro = (x1 == 0) & (x2 == 0)
ax.scatter(*natural(x1[fact], x2[fact]), marker="s", s=60, color=TEXTO, edgecolor="white",
           linewidth=1.2, zorder=5, label="Factorial 2²")
ax.scatter(*natural(x1[axial], x2[axial]), marker="^", s=70, color=TEXTO, edgecolor="white",
           linewidth=1.2, zorder=5, label="Axial (α = √2)")
ax.scatter(*natural(0, 0), marker="o", s=70, facecolor="white", edgecolor=TEXTO, linewidth=1.6,
           zorder=5, label=f"Centro ({centro.sum()} corridas)")
ts, gs = natural(*xs)
ax.scatter([ts], [gs], marker="*", s=230, color=NARANJA, edgecolor="white", linewidth=1.2,
           zorder=6, label="Punto estacionario")
ax.annotate(f"Máximo: {ts:.1f} °C, {gs:.1f} mm\nŷₛ = {ys:.2f}",
            xy=(ts, gs), xytext=(68.6, 4.95), fontsize=9.5, color=TEXTO, ha="left",
            arrowprops=dict(arrowstyle="-", color=TEXTO, lw=0.8, shrinkB=8),
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.92), zorder=7)

ax.set_xlabel("Temperatura (°C)")
ax.set_ylabel("Grosor de la rebanada (mm)")
ax.set_xlim(natural(-1.75, 0)[0], natural(1.75, 0)[0])
ax.set_ylim(natural(0, -1.75)[1], natural(0, 1.75)[1])
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=9.5, handlelength=2.4,
          handletextpad=0.4, columnspacing=1.4)

guardar(fig, 5, "superficie-ccd")
print("beta =", np.round(beta, 3), " xs =", np.round(xs, 3), " ys =", round(ys, 3),
      " lambdas =", np.round(lam, 3), " cresta =", np.round(cresta, 3))
