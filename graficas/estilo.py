"""Estilo común y utilidades para las figuras del libro.

Cada script de esta carpeta importa este módulo, dibuja una figura y la guarda
con `guardar(fig, unidad, nombre)` en src/img/unidadN/nombre.svg.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
IMG = RAIZ / "src" / "img"

# Colores categóricos en orden fijo (no se reciclan) y tintas de texto.
AZUL = "#257de0"
NARANJA = "#f47230"
AQUA = "#00b894"
AMARILLO = "#f2a600"
ROSA = "#ee7fac"
CATEGORICOS = [AZUL, NARANJA, AQUA, AMARILLO, ROSA]
METODOS = ["Solar", "Conveccion", "Tunel", "Infrarrojo"]
NOMBRES_METODOS = {"Solar": "Solar", "Conveccion": "Convección", "Tunel": "Túnel",
                   "Infrarrojo": "Infrarrojo"}
TEXTO = "#191919"
TEXTO_2 = "#666666"
REJILLA = "#e6e6e6"

plt.rcParams.update(
    {
        "svg.fonttype": "none",  # el texto del SVG sigue siendo texto
        "svg.hashsalt": "libro-doe",  # identificadores estables entre corridas
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "font.size": 11,
        "axes.edgecolor": TEXTO_2,
        "axes.labelcolor": TEXTO,
        "axes.titlesize": 11,
        "axes.titleweight": "normal",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": False,
        "grid.color": REJILLA,
        "grid.linewidth": 0.8,
        "xtick.color": TEXTO_2,
        "ytick.color": TEXTO_2,
        "xtick.labelcolor": TEXTO,
        "ytick.labelcolor": TEXTO,
        "lines.linewidth": 2,
        "legend.frameon": False,
        "figure.facecolor": "white",
        "savefig.facecolor": "white",  # una imagen externa no hereda el tema
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.08,
    }
)


def guardar(fig, unidad, nombre):
    """Guarda la figura como SVG en src/img/unidadN/ y devuelve la ruta."""
    carpeta = IMG / f"unidad{unidad}"
    carpeta.mkdir(parents=True, exist_ok=True)
    ruta = carpeta / f"{nombre}.svg"
    fig.savefig(ruta, metadata={"Date": None, "Creator": None})
    plt.close(fig)
    print(f"Figura escrita en {ruta.relative_to(RAIZ)}")
    return ruta
