"""Figura 5.3. La fracción un medio I = ABCD del Ejemplo 5.2 dentro del factorial 2⁴.

El 2⁴ se dibuja como dos cubos en A, B y C, uno por nivel de D. Los vértices de
la fracción llevan su tiempo de secado; los demás quedan huecos.

Datos: datos/u5_secado_2k.csv
Salida: src/img/unidad5/fraccion-2k1-secado.svg
"""

import numpy as np
import pandas as pd

from estilo import AZUL, DATOS, TEXTO, TEXTO_2, guardar, plt

datos = pd.read_csv(DATOS / "u5_secado_2k.csv")
datos["a"] = (datos["temperatura"] == datos["temperatura"].max()).astype(int)
datos["b"] = (datos["aire"] == datos["aire"].max()).astype(int)
datos["c"] = (datos["grosor"] == datos["grosor"].max()).astype(int)
datos["d"] = (datos["pretratamiento"] != "Sin").astype(int)


def proyectar(a, b, c, dx):
    return np.array([dx + a * 2.4 + b * 1.0, c * 2.0 + b * 0.8])


fig, ax = plt.subplots(figsize=(8.6, 3.9))
vertices = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
for d, dx, titulo in [(0, 0.0, "D: sin pretratamiento"), (1, 5.2, "D: ácido cítrico")]:
    for v in vertices:
        for eje in range(3):
            if v[eje] == 0:
                w = list(v)
                w[eje] = 1
                p, q = proyectar(*v, dx), proyectar(*w, dx)
                oculta = (0, 1, 0) in (v, tuple(w))
                ax.plot([p[0], q[0]], [p[1], q[1]], color=TEXTO_2, lw=1.2,
                        ls=(0, (4, 3)) if oculta else "-", zorder=1)
    for a, b, c in vertices:
        x, y = proyectar(a, b, c, dx)
        en_fraccion = (a + b + c + d) % 2 == 0  # producto de signos ABCD = +1
        nombre = "".join(l for l, on in zip("abcd", (a, b, c, d)) if on) or "(1)"
        # Posición de los rótulos: lejos de las aristas que salen de cada vértice.
        if a == 0 and b == 0:
            val = (x - 0.13, y + 0.05, "right", "bottom")
            nom = (x - 0.13, y - 0.05, "right", "top")
        elif a == 0 and b == 1:
            val = (x - 0.13, y + 0.05, "right", "bottom")
            nom = (x + 0.12, y - 0.08, "left", "top")
        elif a == 1 and b == 0:
            val = (x + 0.13, y - 0.08, "left", "top")
            nom = (x + 0.13, y - 0.38, "left", "top")
        else:
            val = (x + 0.13, y + 0.05, "left", "bottom")
            nom = (x + 0.13, y - 0.05, "left", "top")
        if en_fraccion:
            t = datos[(datos.a == a) & (datos.b == b) & (datos.c == c) & (datos.d == d)]["tiempo"]
            ax.scatter([x], [y], s=80, color=AZUL, edgecolor="white", linewidth=1.4, zorder=3)
            ax.text(val[0], val[1], f"{t.iloc[0]:.1f}", ha=val[2], va=val[3], fontsize=10.5,
                    fontweight="bold", color=TEXTO)
            ax.text(nom[0], nom[1], nombre, ha=nom[2], va=nom[3], fontsize=9, color=TEXTO,
                    style="italic")
        else:
            ax.scatter([x], [y], s=46, facecolor="white", edgecolor=TEXTO_2, linewidth=1.3,
                       zorder=3)
            nom_h = (x + 0.13, y - 0.08, "left", "top") if a == 1 and b == 0 else nom
            ax.text(nom_h[0], nom_h[1], nombre, ha=nom_h[2], va=nom_h[3], fontsize=9,
                    color=TEXTO_2, style="italic")
    ax.text(dx + 1.7, -0.95, titulo, ha="center", va="top", fontsize=10.5, color=TEXTO)

ax.text(4.8, 3.35, "A: temperatura → derecha   ·   B: aire → fondo   ·   C: grosor → arriba",
        ha="center", va="bottom", fontsize=9.5, color=TEXTO_2)
ax.set_xlim(-0.9, 10.4)
ax.set_ylim(-1.4, 3.7)
ax.set_aspect("equal")
ax.axis("off")

guardar(fig, 5, "fraccion-2k1-secado")
