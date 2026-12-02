"""Tests del resumen de las mediciones. No usan el LLM ni la búsqueda."""

import pandas as pd

from src.rag.evaluators.resumen import (con_pagina, numero, tabla_configuraciones, tabla_corridas, tabla_juez,
                                        tabla_preguntas, tabla_robustez, tabla_tamanos, tabla_variantes)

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


def test_tabla_corridas():
    """Una fila por corrida, con los aciertos, las citas y el costo total."""
    corrida = pd.DataFrame([
        {"id": "eval-01", "forma": "opciones", "veredicto": "aprobada", "vueltas": 1, "acierta": True,
         "acierta_tutor_solo": True, "cita_pagina": True, "segunda_vuelta": None, "parecido": 0.9, "segundos": 5.0,
         "segundos_tutor": 3.0, "segundos_verificador": 2.0, "tokens_entrada": 5000, "tokens_salida": 300,
         "costo": 0.0006, "conjunto": "practica", "k_candidatos": 20, "k_fragmentos": 5},
        {"id": "eval-02", "forma": "libre", "veredicto": "sin_respaldo", "vueltas": 2, "acierta": False,
         "acierta_tutor_solo": False, "cita_pagina": False, "segunda_vuelta": "arruino", "parecido": 0.7,
         "segundos": 11.0, "segundos_tutor": 7.0, "segundos_verificador": 4.0, "tokens_entrada": 9000,
         "tokens_salida": 600, "costo": 0.0012, "conjunto": "practica", "k_candidatos": 20, "k_fragmentos": 5},
    ])
    texto = tabla_corridas({"final": corrida, "final_2": corrida})
    assert texto.startswith("| Corrida | Aciertos | Cita la página esperada | Sin respaldo |")
    assert "| final_2 | 1 de 2 | 1 de 2 | 1 | 0.8 | 8.0 | 10.7 | 0.0018 |" in texto


def test_tabla_tamanos():
    """Solo las filas con los fragmentos que recibe el tutor, una por cantidad de candidatos."""
    tamanos = pd.DataFrame({"candidatos": [20, 20, 30], "fragmentos": [4, 5, 5], "recall": [0.8, 0.8722, 0.9167],
                            "segundos_p50": [0.5, 0.558, 0.829], "segundos_p95": [0.6, 0.662, 0.995]})
    texto = tabla_tamanos(tamanos, 5)
    assert "| 20 | 0.87 | 0.56 | 0.66 |" in texto
    assert "| 30 | 0.92 | 0.83 | 0.99 |" in texto
    assert texto.count("\n") == 3


def test_tabla_configuraciones():
    """Junta las corridas que solo difieren en el final _2 o _3 y promedia sus resúmenes."""
    filas = [{"id": "eval-01", "forma": "opciones", "veredicto": "aprobada", "vueltas": 1, "acierta": True,
              "acierta_tutor_solo": True, "cita_pagina": True, "segunda_vuelta": None, "parecido": 0.9,
              "segundos": 4.0, "segundos_tutor": 3.0, "segundos_verificador": 1.0, "tokens_entrada": 5000,
              "tokens_salida": 300, "costo": 0.0006, "conjunto": "practica", "k_candidatos": 20, "k_fragmentos": 5}]
    una = pd.DataFrame(filas)
    otra = pd.DataFrame([{**filas[0], "acierta": False, "segundos": 6.0, "tokens_entrada": 7000, "costo": 0.0008}])
    texto = tabla_configuraciones({"final": una, "final_2": otra})
    assert "| final | 20 | 5 | 2 | 0.5 de 1 | 5.0 | 5.0 | 3.0 | 1.0 | 6000 | 300 | 0.00070 | 0.0007 |" in texto
    assert texto.count("\n") == 2


def test_tabla_juez():
    """Cada métrica del juez con su mediana, su promedio y cuántas sacaron 1, sin contar las que faltan."""
    juzgada = pd.DataFrame({"relevancia": [1.0, 1.0, 0.0], "fidelidad": [1.0, 0.5, None]})
    texto = tabla_juez({"test": juzgada})
    assert "| Corrida juzgada | Answer Relevancy | Faithfulness |" in texto
    assert ("| test | mediana 1.00, promedio 0.67, con 1: 2 de 3 | mediana 0.75, promedio 0.75, con 1: 1 de 2 |"
            in texto)


def test_tabla_robustez():
    """Cada métrica queda como original → versión cambiada."""
    por_tipo = pd.DataFrame([{"tipo": "paráfrasis", "parejas": 2, "aciertos_original": "6 de 6",
                              "aciertos_version": "6 de 6", "recall_original": 1.0, "recall_version": 0.25,
                              "mrr_original": 0.75, "mrr_version": 0.25, "ndcg_original": 0.78,
                              "ndcg_version": 0.19, "context_recall_original": 1.0,
                              "context_recall_version": 0.5}])
    assert ("| paráfrasis | 2 | 6 de 6 → 6 de 6 | 1.00 → 0.25 | 0.75 → 0.25 | 0.78 → 0.19 | 1.00 → 0.50 |"
            in tabla_robustez(por_tipo))
