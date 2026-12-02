"""Resumen de las mediciones en un solo Markdown, para leerlas sin abrir los CSV.

Usa las tablas que ya están en reports/. No vuelve a buscar ni llama al LLM.
"""

import re

import pandas as pd

from src.rag.evaluators.juez import METRICAS
from src.rag.evaluators.sistema import NOMBRES, resumir, tabla_md

# Lo que se muestra de cada corrida del sistema completo. El resto está en corridas.md.
COLUMNAS_CORRIDA = ["corrida", "aciertos", "cita_pagina", "sin_respaldo", "parecido_promedio",
                    "segundos_p50", "segundos_p95", "costo_total"]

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


def tabla_corridas(corridas: dict[str, pd.DataFrame]) -> str:
    """Una fila por corrida del sistema completo, con las mismas medidas que corridas.md."""
    resumenes = [resumir(nombre, tabla) for nombre, tabla in corridas.items()]
    return "\n".join(tabla_md(resumenes, {columna: NOMBRES[columna] for columna in COLUMNAS_CORRIDA}))


def tabla_tamanos(tamanos: pd.DataFrame, fragmentos: int) -> str:
    """La búsqueda del sistema con cada cantidad de candidatos, con los fragmentos que recibe el tutor."""
    filas = ["| Candidatos | Recall | Segundos p50 | Segundos p95 |", "|---|---|---|---|"]
    for fila in tamanos[tamanos["fragmentos"] == fragmentos].itertuples():
        filas.append(f"| {fila.candidatos} | {numero(fila.recall)} | {numero(fila.segundos_p50)} "
                     f"| {numero(fila.segundos_p95)} |")
    return "\n".join(filas)


def tabla_configuraciones(corridas: dict[str, pd.DataFrame]) -> str:
    """Una fila por configuración, con el promedio de sus corridas.

    Las corridas de una misma configuración comparten el nombre, salvo el final _2 o _3.
    """
    grupos: dict[str, list[dict]] = {}
    for nombre, tabla in corridas.items():
        grupos.setdefault(re.sub(r"_\d+$", "", nombre), []).append(resumir(nombre, tabla))
    filas = ["| Configuración | Candidatos | Fragmentos | Corridas | Aciertos | Segundos p50 | Segundos p95 "
             "| Tutor p50 (s) | Verificador p50 (s) | Tokens de entrada | Tokens de salida "
             "| Costo por pregunta (US$) | Costo total (US$) |", "|---|" + "---|" * 12]
    for nombre, resumenes in grupos.items():
        promedio = lambda clave: sum(r[clave] for r in resumenes) / len(resumenes)
        aciertos = sum(int(r["aciertos"].split(" de ")[0]) for r in resumenes) / len(resumenes)
        total = resumenes[0]["aciertos"].split(" de ")[1]
        filas.append(f"| {nombre} | {resumenes[0]['candidatos']} | {resumenes[0]['fragmentos']} | {len(resumenes)} "
                     f"| {aciertos:.1f} de {total} | {promedio('segundos_p50'):.1f} | {promedio('segundos_p95'):.1f} "
                     f"| {promedio('tutor_p50'):.1f} | {promedio('verificador_p50'):.1f} "
                     f"| {promedio('entrada_promedio'):.0f} | {promedio('salida_promedio'):.0f} "
                     f"| {promedio('costo_promedio'):.5f} | {promedio('costo_total'):.4f} |")
    return "\n".join(filas)


def tabla_juez(juzgadas: dict[str, pd.DataFrame]) -> str:
    """Una fila por corrida juzgada: mediana, promedio y cuántas sacaron 1 en cada métrica de DeepEval."""
    nombres = [explicacion.split(":")[0] for explicacion in METRICAS.values()]
    filas = ["| Corrida juzgada | " + " | ".join(nombres) + " |", "|---|" + "---|" * len(METRICAS)]
    for nombre, tabla in juzgadas.items():
        celdas = []
        for metrica in METRICAS:
            notas = tabla[metrica].dropna()
            celdas.append(f"mediana {notas.median():.2f}, promedio {notas.mean():.2f}, "
                          f"con 1: {int((notas == 1).sum())} de {len(notas)}")
        filas.append(f"| {nombre} | " + " | ".join(celdas) + " |")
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
