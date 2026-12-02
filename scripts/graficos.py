"""Figuras 2 y 3 del informe: la búsqueda con el test y la robustez.

Uso, desde la raíz del proyecto, después de evaluar_busqueda con el test y comparar_robustez:
    uv run --with matplotlib==3.11.2 python -m scripts.graficos

Lee reports/test/busqueda_promedios.csv y reports/robustez/caida.csv, y guarda las dos
imágenes en reports/figuras/. No llama al modelo de lenguaje.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as Trazo
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "reports" / "figuras"

# Colores de las series y del texto.
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600"]
TEXTO = "#191919"
TEXTO_2 = "#666666"
GRILLA = "#e6e6e6"

plt.rcParams.update({
    "font.family": "Arial",
    "font.size": 9,
    "text.color": TEXTO,
    "axes.labelcolor": TEXTO_2,
    "xtick.color": TEXTO,
    "ytick.color": TEXTO_2,
})

coma = FuncFormatter(lambda v, _: f"{v:.2f}".replace(".", ",").rstrip("0").rstrip(",") if v else "0")


def leer(ruta: Path) -> list[dict]:
    with open(ruta, encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def barras(ax, lista: list[tuple[float, float, float, str]], radio_px: float = 8) -> None:
    """Barras con la punta redondeada y la base recta, apoyadas en cero.

    Se dibujan al final, con el gráfico ya armado, para que el radio sea el mismo en x y en y.
    """
    ax.figure.canvas.draw()
    inversa = ax.transData.inverted()
    (x0, y0), (x1, y1) = inversa.transform([(0, 0), (radio_px, radio_px)])
    rx, ry = abs(x1 - x0), abs(y1 - y0)
    for x, alto, ancho, color in lista:
        if alto <= 0:
            continue
        r_y = min(ry, alto)
        puntos = [(x, 0), (x, alto - r_y), (x, alto), (x + rx, alto), (x + ancho - rx, alto),
                  (x + ancho, alto), (x + ancho, alto - r_y), (x + ancho, 0), (x, 0)]
        codigos = [Trazo.MOVETO, Trazo.LINETO, Trazo.CURVE3, Trazo.CURVE3, Trazo.LINETO,
                   Trazo.CURVE3, Trazo.CURVE3, Trazo.LINETO, Trazo.CLOSEPOLY]
        ax.add_patch(PathPatch(Trazo(puntos, codigos), facecolor=color, linewidth=0))


def ejes(ax, etiquetas: list[str], centros: list[float]) -> None:
    ax.set_ylim(0, 1.08)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.yaxis.set_major_formatter(coma)
    ax.set_xticks(centros)
    ax.set_xticklabels(etiquetas)
    ax.grid(axis="y", color=GRILLA, linewidth=0.8)
    ax.set_axisbelow(True)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.tick_params(axis="both", length=0, pad=6)


def leyenda(ax, nombres: list[str], colores: list[str]) -> None:
    manijas = [Rectangle((0, 0), 1, 1, facecolor=c, linewidth=0) for c in colores]
    ax.legend(manijas, nombres, loc="upper left", bbox_to_anchor=(0, 1.16), ncol=len(nombres),
              frameon=False, handlelength=1, handleheight=1, columnspacing=1.6, fontsize=9)


def valor(ax, x: float, y: float) -> None:
    ax.text(x, y + 0.025, f"{y:.2f}".replace(".", ","), ha="center", va="bottom", fontsize=8, color=TEXTO)


def figura_busqueda() -> None:
    """Recall@5, MRR, nDCG@5 y context recall de cada variante con las preguntas del test."""
    filas = {f["variante"]: f for f in leer(RAIZ / "reports/test/busqueda_promedios.csv") if f["k"] == "5"}
    variantes = [("bm25", "BM25 solo"), ("embeddings", "Embeddings solos"), ("hibrida", "Fusión RRF"),
                 ("hibrida_reranking", "Fusión con re-ranker")]
    metricas = [("recall", "Recall@5"), ("mrr", "MRR"), ("ndcg", "nDCG@5"), ("context_recall", "Context recall")]
    ancho, hueco = 0.18, 0.02
    fig, ax = plt.subplots(figsize=(6.3, 2.9), dpi=220)
    centros, lista = [], []
    for i, (clave, _) in enumerate(variantes):
        inicio = i - (len(metricas) * ancho + (len(metricas) - 1) * hueco) / 2
        for j, (metrica, _) in enumerate(metricas):
            x = inicio + j * (ancho + hueco)
            alto = float(filas[clave][metrica])
            lista.append((x, alto, ancho, SERIES[j]))
            if clave == "hibrida_reranking":
                valor(ax, x + ancho / 2, alto)
        centros.append(i)
    ax.set_xlim(-0.6, len(variantes) - 0.4)
    ejes(ax, [nombre for _, nombre in variantes], centros)
    leyenda(ax, [nombre for _, nombre in metricas], SERIES[:len(metricas)])
    fig.tight_layout()
    barras(ax, lista)
    fig.savefig(SALIDA / "figura2_busqueda_test.png", facecolor="white")


def figura_robustez() -> None:
    """Promedio de las 8 parejas: pregunta original contra versión cambiada."""
    todas = next(f for f in leer(RAIZ / "reports/robustez/caida.csv") if f["tipo"] == "todas")

    def fraccion(texto: str) -> float:
        hechos, _, total = texto.split()
        return int(hechos) / int(total)

    metricas = [
        ("Aciertos", fraccion(todas["aciertos_original"]), fraccion(todas["aciertos_version"])),
        ("Recall@5", float(todas["recall_original"]), float(todas["recall_version"])),
        ("MRR", float(todas["mrr_original"]), float(todas["mrr_version"])),
        ("nDCG@5", float(todas["ndcg_original"]), float(todas["ndcg_version"])),
        ("Context recall", float(todas["context_recall_original"]), float(todas["context_recall_version"])),
    ]
    ancho, hueco = 0.3, 0.02
    fig, ax = plt.subplots(figsize=(6.3, 2.9), dpi=220)
    lista = []
    for i, (_, original, version) in enumerate(metricas):
        lista.append((i - ancho - hueco / 2, original, ancho, SERIES[0]))
        lista.append((i + hueco / 2, version, ancho, SERIES[1]))
        valor(ax, i - hueco / 2 - ancho / 2, original)
        valor(ax, i + hueco / 2 + ancho / 2, version)
    ax.set_xlim(-0.6, len(metricas) - 0.4)
    ejes(ax, [nombre for nombre, _, _ in metricas], list(range(len(metricas))))
    leyenda(ax, ["Pregunta original", "Versión cambiada"], SERIES[:2])
    fig.tight_layout()
    barras(ax, lista)
    fig.savefig(SALIDA / "figura3_robustez.png", facecolor="white")


if __name__ == "__main__":
    SALIDA.mkdir(parents=True, exist_ok=True)
    figura_busqueda()
    figura_robustez()
