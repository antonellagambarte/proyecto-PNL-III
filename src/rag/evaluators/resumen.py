"""Resumen de las mediciones de la búsqueda en un solo Markdown, para leerlas sin abrir los CSV.

Usa las tablas que ya están en reports/. No vuelve a buscar ni llama al LLM.
"""

import pandas as pd

VARIANTES = {"bm25": "BM25 solo", "embeddings": "Embeddings solos", "hibrida": "Fusión RRF",
             "hibrida_reranking": "Fusión con re-ranker"}
SISTEMA = "hibrida_reranking"


def numero(valor: float, decimales: int = 2) -> str:
    """El valor redondeado, o una raya si no se pudo medir."""
    return "—" if pd.isna(valor) else f"{valor:.{decimales}f}"


def con_pagina(por_pregunta: pd.DataFrame) -> pd.Series:
    """Por variante, en cuántas preguntas vino al menos una página correcta (Recall mayor que 0)."""
    return (por_pregunta["recall"] > 0).groupby(por_pregunta["variante"], sort=False).sum()


def tabla_variantes(promedios: pd.DataFrame, por_pregunta: pd.DataFrame, tiempos: pd.DataFrame) -> str:
    """Una fila por variante: las métricas promedio, las preguntas con alguna página correcta y los segundos."""
    total = por_pregunta["id"].nunique()
    alguna = con_pagina(por_pregunta)
    segundos = tiempos.set_index("variante")
    filas = ["| Variante | Precision | Recall | nDCG | MRR | Context recall | Con alguna página correcta "
             "| Segundos p50 | Segundos p95 |", "|---|---|---|---|---|---|---|---|---|"]
    for fila in promedios.itertuples():
        filas.append(f"| {VARIANTES[fila.variante]} | {numero(fila.precision)} | {numero(fila.recall)} "
                     f"| {numero(fila.ndcg)} | {numero(fila.mrr)} | {numero(fila.context_recall)} "
                     f"| {alguna[fila.variante]} de {total} | {numero(segundos.loc[fila.variante, 'p50'], 3)} "
                     f"| {numero(segundos.loc[fila.variante, 'p95'], 3)} |")
    return "\n".join(filas)


def tabla_preguntas(por_pregunta: pd.DataFrame, textos: dict[str, str]) -> str:
    """Una fila por pregunta con la búsqueda del sistema: si trajo alguna página correcta y sus métricas."""
    filas = ["| Pregunta | Texto | Alguna página correcta | Recall | MRR | Context recall |",
             "|---|---|---|---|---|---|"]
    for fila in por_pregunta[por_pregunta["variante"] == SISTEMA].itertuples():
        texto = " ".join(textos[fila.id].split()).replace("|", "/")
        texto = texto if len(texto) <= 90 else texto[:89] + "…"
        filas.append(f"| {fila.id} | {texto} | {'Sí' if fila.recall > 0 else '**No**'} | {numero(fila.recall)} "
                     f"| {numero(fila.mrr)} | {numero(fila.context_recall)} |")
    return "\n".join(filas)


def tabla_robustez(por_tipo: pd.DataFrame) -> str:
    """Una fila por tipo de cambio: cada métrica de la pregunta original → la de su versión cambiada."""
    filas = ["| Tipo de cambio | Parejas | Aciertos | Recall | MRR | nDCG | Context recall |",
             "|---|---|---|---|---|---|---|"]
    for fila in por_tipo.to_dict("records"):
        celdas = [f"{fila['aciertos_original']} → {fila['aciertos_version']}"]
        celdas += [f"{numero(fila[f'{m}_original'])} → {numero(fila[f'{m}_version'])}"
                   for m in ("recall", "mrr", "ndcg", "context_recall")]
        filas.append(f"| {fila['tipo']} | {fila['parejas']} | " + " | ".join(celdas) + " |")
    return "\n".join(filas)
