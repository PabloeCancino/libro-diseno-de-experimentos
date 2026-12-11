"""Figura 5.2. Proyección del Ejemplo 5.1 en un cubo 2³ con A, B y C.

En cada vértice se escriben los dos tiempos observados, sin y con
pretratamiento (D), que funcionan como réplicas.

Datos: datos/u5_secado_2k.csv
Salida: src/img/unidad5/cubo-2k-secado.svg
"""

import numpy as np
import pandas as pd

from estilo import AZUL, DATOS, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u5_secado_2k.csv")
datos["a"] = (datos["temperatura"] == datos["temperatura"].max()).astype(int)
datos["b"] = (datos["aire"] == datos["aire"].max()).astype(int)
datos["c"] = (datos["grosor"] == datos["grosor"].max()).astype(int)
datos["d"] = (datos["pretratamiento"] != "Sin").astype(int)


def proyectar(a, b, c):
    """Proyección oblicua: A a la derecha, C hacia arriba, B hacia el fondo."""
    return np.array([a * 3.0 + b * 1.25, c * 2.4 + b * 1.0])


fig, ax = plt.subplots(figsize=(6.8, 4.8))
vertices = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
for v in vertices:
    for eje in range(3):
        if v[eje] == 0:
            w = list(v)
            w[eje] = 1
            p, q = proyectar(*v), proyectar(*w)
            oculta = v[1] == 1 or w[1] == 1 and (v[0] == 0 and v[2] == 0)
            estilo = (0, (4, 3)) if (v == (0, 1, 0) or (eje == 1 and v == (0, 0, 0))) else "-"
            ax.plot([p[0], q[0]], [p[1], q[1]], color=TEXTO_2, lw=1.3, ls=estilo, zorder=1)

for a, b, c in vertices:
    filas = datos[(datos.a == a) & (datos.b == b) & (datos.c == c)].sort_values("d")
    t_sin, t_con = filas["tiempo"].to_numpy()
    x, y = proyectar(a, b, c)
    ax.scatter([x], [y], s=46, color=AZUL, edgecolor="white", linewidth=1.3, zorder=3)
    nombre = "".join(l for l, on in zip("abc", (a, b, c)) if on) or "(1)"
    dx = 0.14 if a == 1 else -0.14
    if a == 1 and b == 0:  # bajo la arista que va hacia el fondo
        dy_val, dy_nom = -0.1, -0.42
        va_val = "top"
    else:
        dy_val, dy_nom = 0.06, -0.1
        va_val = "bottom"
    ha_val = "left" if a else "right"
    if (a, b, c) == (1, 0, 1):  # dentro de la cara frontal, lejos de las aristas traseras
        dx, ha_val = -0.14, "right"
    if (a, b, c) == (0, 1, 0):  # vértice oculto: el valor va dentro de la cara frontal
        dx, dy_val, va_val, ha_val = 0.12, 0.06, "bottom", "left"
    ax.text(x + dx, y + dy_val, f"{t_sin:.1f} | {t_con:.1f}", ha=ha_val,
            va=va_val, fontsize=10.5, color=TEXTO, fontweight="bold")
    if a == 0 and b == 1:  # vértices del fondo a la izquierda: el hueco libre es abajo a la derecha
        ax.text(x + 0.12, y - 0.1, nombre, ha="left", va="top", fontsize=9, color=TEXTO_2,
                style="italic")
    elif (a, b, c) == (1, 0, 1):
        ax.text(x + 0.14, y + dy_nom, nombre, ha="left", va="top", fontsize=9, color=TEXTO_2,
                style="italic")
    else:
        ax.text(x + dx, y + dy_nom, nombre, ha="left" if a else "right", va="top", fontsize=9,
                color=TEXTO_2, style="italic")

# Rótulos de los ejes del cubo.
ax.annotate("", xy=proyectar(1, 0, 0) + [0, -0.55], xytext=proyectar(0, 0, 0) + [0, -0.55],
            arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.1))
ax.text(1.5, -0.8, "A: temperatura  60 → 70 °C", ha="center", va="top", fontsize=10, color=TEXTO)
pb0, pb1 = proyectar(1, 0, 0) + [1.05, -0.75], proyectar(1, 1, 0) + [1.05, -0.75]
ax.annotate("", xy=pb1, xytext=pb0, arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.1))
ax.text(pb1[0] + 0.12, pb1[1] - 0.05, "B: aire\n1.0 → 2.0 m/s",
        ha="left", va="center", fontsize=10, color=TEXTO)
pc0, pc1 = proyectar(0, 0, 0) + [-2.0, 0], proyectar(0, 0, 1) + [-2.0, 0]
ax.annotate("", xy=pc1, xytext=pc0, arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.1))
ax.text(pc0[0] - 0.12, (pc0[1] + pc1[1]) / 2, "C: grosor\n3 → 5 mm", ha="right", va="center",
        fontsize=10, color=TEXTO)

ax.text(2.1, 4.25, "En cada vértice: tiempo de secado (h) sin | con pretratamiento",
        ha="center", va="bottom", fontsize=9.5, color=TEXTO_2)
ax.set_xlim(-3.5, 7.6)
ax.set_ylim(-1.2, 4.6)
ax.set_aspect("equal")
ax.axis("off")

guardar(fig, 5, "cubo-2k-secado")
