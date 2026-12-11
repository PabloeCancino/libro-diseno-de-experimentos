"""Figura 1.1. Las 24 charolas del Ejemplo 1.1 repartidas en seis días, sin bloquear y bloqueando.

El panel izquierdo es exactamente la aleatorización del código de la Sección 1.5.2
(semilla 264), con las corridas 1 a 4 en el día 1, 5 a 8 en el día 2, y así.
El derecho aleatoriza los cuatro métodos dentro de cada día.

Salida: src/img/unidad1/croquis-bloqueo.svg
"""

import numpy as np
from matplotlib.patches import FancyBboxPatch

from estilo import CATEGORICOS, METODOS, NOMBRES_METODOS, TEXTO, TEXTO_2, guardar, plt

COLOR = dict(zip(METODOS, CATEGORICOS))
LETRA = {"Solar": "S", "Conveccion": "C", "Tunel": "T", "Infrarrojo": "I"}

rng = np.random.default_rng(seed=264)
sin_bloquear = rng.permutation(np.repeat(METODOS, 6)).reshape(6, 4)

rng = np.random.default_rng(seed=264)
bloqueado = np.array([rng.permutation(METODOS) for _ in range(6)])

fig, ejes = plt.subplots(1, 2, figsize=(8.6, 3.9))
titulos = ["Completamente al azar", "En bloques (un día = un bloque)"]
for ax, plan, titulo in zip(ejes, [sin_bloquear, bloqueado], titulos):
    for dia in range(6):
        for pos in range(4):
            metodo = plan[dia, pos]
            ax.add_patch(FancyBboxPatch((dia + 0.08, 3 - pos + 0.08), 0.84, 0.84,
                                        boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor=COLOR[metodo], edgecolor="white", lw=2))
            ax.text(dia + 0.5, 3 - pos + 0.5, LETRA[metodo], ha="center", va="center",
                    fontsize=12, fontweight="bold", color=TEXTO)
        faltan = [LETRA[m] for m in METODOS if m not in plan[dia]]
        if faltan and plan is sin_bloquear:
            ax.text(dia + 0.5, -0.18, "sin " + ", ".join(faltan), ha="center", va="top",
                    fontsize=8.5, color=TEXTO_2)
    ax.set_xlim(0, 6)
    ax.set_ylim(-0.6, 4.05)
    ax.set_xticks(np.arange(6) + 0.5, [f"Día {d}" for d in range(1, 7)])
    ax.tick_params(axis="x", length=0, pad=16)
    ax.set_yticks([])
    for lado in ("left", "bottom"):
        ax.spines[lado].set_visible(False)
    ax.set_title(titulo, color=TEXTO, pad=6)
    ax.set_aspect("equal")

leyenda = [plt.Rectangle((0, 0), 1, 1, facecolor=COLOR[m]) for m in METODOS]
fig.legend(leyenda, [f"{LETRA[m]}: {NOMBRES_METODOS[m]}" for m in METODOS], loc="lower center",
           ncol=4, bbox_to_anchor=(0.5, -0.04), handlelength=1.1, columnspacing=1.6)
fig.subplots_adjust(wspace=0.12)

guardar(fig, 1, "croquis-bloqueo")
print(sin_bloquear)
