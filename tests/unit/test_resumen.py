"""Tests del resumen de las mediciones. No usan el LLM ni la búsqueda."""

import pandas as pd

from src.rag.evaluators.resumen import con_pagina, numero, tabla_preguntas, tabla_robustez, tabla_variantes

POR_PREGUNTA = pd.DataFrame({
    "id": ["p-01", "p-01", "p-02", "p-02"],
    "variante": ["bm25", "hibrida_reranking", "bm25", "hibrida_reranking"],
    "recall": [0.0, 1.0, 0.0, 0.5], "mrr": [0.0, 1.0, 0.0, 0.5],
    "context_recall": [0.0, 1.0, None, None],
})


def test_numero():
    """Redondea a dos decimales y pone una raya donde no se pudo medir."""
    assert numero(0.8666) == "0.87"
    assert numero(0.4676, 3) == "0.468"
    assert numero(float("nan")) == "—"


def test_con_pagina():
    """Cuenta las preguntas con Recall mayor que 0, aunque solo haya llegado parte de las páginas."""
    assert con_pagina(POR_PREGUNTA).to_dict() == {"bm25": 0, "hibrida_reranking": 2}


def test_tabla_variantes():
    """Cada variante con su nombre, sus promedios, las preguntas con alguna página y los segundos."""
    promedios = pd.DataFrame({"variante": ["hibrida_reranking"], "precision": [0.2], "recall": [0.75],
                              "ndcg": [0.7], "mrr": [0.75], "context_recall": [1.0]})
    tiempos = pd.DataFrame({"variante": ["hibrida_reranking"], "p50": [0.4676], "p95": [0.68]})
    texto = tabla_variantes(promedios, POR_PREGUNTA, tiempos)
    assert "| Fusión con re-ranker | 0.20 | 0.75 | 0.70 | 0.75 | 1.00 | 2 de 2 | 0.468 | 0.680 |" in texto


def test_tabla_preguntas():
    """Solo la búsqueda del sistema, con el texto de la pregunta y una raya en el context recall sin medir."""
    texto = tabla_preguntas(POR_PREGUNTA, {"p-01": "¿Cuál es la máxima?", "p-02": "¿Y la | mínima?"})
    assert "| p-01 | ¿Cuál es la máxima? | Sí | 1.00 | 1.00 | 1.00 |" in texto
    assert "| p-02 | ¿Y la / mínima? | Sí | 0.50 | 0.50 | — |" in texto
    assert texto.count("\n") == 3


def test_tabla_robustez():
    """Cada métrica queda como original → versión cambiada."""
    por_tipo = pd.DataFrame([{"tipo": "paráfrasis", "parejas": 2, "aciertos_original": "6 de 6",
                              "aciertos_version": "6 de 6", "recall_original": 1.0, "recall_version": 0.25,
                              "mrr_original": 0.75, "mrr_version": 0.25, "ndcg_original": 0.78,
                              "ndcg_version": 0.19, "context_recall_original": 1.0,
                              "context_recall_version": 0.5}])
    assert ("| paráfrasis | 2 | 6 de 6 → 6 de 6 | 1.00 → 0.25 | 0.75 → 0.25 | 0.78 → 0.19 | 1.00 → 0.50 |"
            in tabla_robustez(por_tipo))
