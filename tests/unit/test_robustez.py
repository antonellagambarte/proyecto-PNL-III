"""Tests de la comparación de robustez. No usan el LLM ni la búsqueda."""

import pandas as pd

from src.rag.evaluators.robustez import caida, markdown_caida, parejas

PREGUNTAS = [{"id": "r-01", "tipo": "original"}, {"id": "r-02", "tipo": "paráfrasis", "original": "r-01"},
             {"id": "r-03", "tipo": "original"}, {"id": "r-04", "tipo": "corta", "original": "r-03"}]
IDS = ["r-01", "r-02", "r-03", "r-04"]
CORRIDAS = [pd.DataFrame({"id": IDS, "acierta": [True, True, True, False]}),
            pd.DataFrame({"id": IDS, "acierta": [True, False, True, True]})]
BUSQUEDA = pd.DataFrame({"id": IDS, "recall": [1.0, 0.0, 1.0, 1.0], "mrr": [1.0, 0.0, 1.0, 0.5],
                         "ndcg": [1.0, 0.0, 1.0, 0.6], "context_recall": [1.0, 0.0, None, None]})


def test_parejas():
    """Cada versión queda con su original y su tipo de cambio."""
    assert parejas(PREGUNTAS) == [("r-01", "r-02", "paráfrasis"), ("r-03", "r-04", "corta")]


def test_caida():
    """Los aciertos suman las corridas, y la caída es lo de la original menos lo de la versión."""
    tipos = caida(PREGUNTAS, CORRIDAS, BUSQUEDA)[0].set_index("tipo")
    assert tipos.loc["paráfrasis", "aciertos_original"] == "2 de 2"
    assert tipos.loc["paráfrasis", "aciertos_version"] == "1 de 2"
    assert tipos.loc["paráfrasis", "mrr_caida"] == 1.0
    assert (tipos.loc["todas", "mrr_original"], tipos.loc["todas", "mrr_version"]) == (1.0, 0.25)
    assert tipos.loc["todas", "mrr_caida"] == 0.75


def test_caida_sin_medir():
    """El context recall se promedia solo en las parejas donde se puede medir en las dos preguntas."""
    tipos = caida(PREGUNTAS, CORRIDAS, BUSQUEDA)[0].set_index("tipo")
    assert tipos.loc["corta", "context_recall_parejas"] == 0
    assert pd.isna(tipos.loc["corta", "context_recall_caida"])
    assert tipos.loc["todas", "context_recall_parejas"] == 1
    assert tipos.loc["todas", "context_recall_caida"] == 1.0


def test_markdown_caida():
    """El reporte muestra original → versión con la caída, y una raya donde no se puede medir."""
    texto = markdown_caida(*caida(PREGUNTAS, CORRIDAS, BUSQUEDA), corridas=2, k=5)
    assert "| paráfrasis | 1 | 2 de 2 → 1 de 2 | 1.00 → 0.00 (caída 1.00) |" in texto
    assert "| corta | r-03 | r-04 | 2 de 2 → 1 de 2 | 1.00 → 1.00 | 1.00 → 0.50 | 1.00 → 0.60 | — |" in texto
    assert "no se puede en r-03 y sus versiones" in texto
