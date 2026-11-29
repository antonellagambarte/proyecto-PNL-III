"""Robustez: si la misma pregunta, escrita de otra forma, rinde igual.

Cada versión (con errores, paráfrasis, corta o larga) tiene su original en el mismo conjunto. La caída es lo que
da la original menos lo que da la versión: 0 quiere decir que el cambio no afectó.
"""

import pandas as pd

from src.rag.evaluators.sistema import de, tabla_md

# Las métricas de la búsqueda sola que se comparan, con su nombre en el reporte.
BUSQUEDA = {"recall": "Recall@k", "mrr": "MRR", "ndcg": "nDCG@k", "context_recall": "Context recall"}


def parejas(preguntas: list[dict]) -> list[tuple[str, str, str]]:
    """Cada versión con su original: (original, versión, tipo de cambio)."""
    return [(p["original"], p["id"], p["tipo"]) for p in preguntas if p.get("original")]


def caida(preguntas: list[dict], corridas: list[pd.DataFrame],
          busqueda: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """La original contra la versión, por pareja y por tipo de cambio (con una fila para todas).

    corridas: las tablas de evaluar_sistema, una por corrida. busqueda: una fila por pregunta, de una sola
    variante y un solo k. Los aciertos suman todas las corridas. Las métricas de búsqueda se promedian solo
    entre las parejas donde se pueden medir en las dos preguntas.
    """
    aciertos = pd.concat(corridas).groupby("id")["acierta"].apply(list)
    busqueda = busqueda.set_index("id")
    por_pareja = []
    for original, version, tipo in parejas(preguntas):
        fila = {"tipo": tipo, "original": original, "version": version,
                "aciertos_original": de(pd.Series(aciertos[original])),
                "aciertos_version": de(pd.Series(aciertos[version]))}
        for metrica in BUSQUEDA:
            fila[f"{metrica}_original"] = busqueda.loc[original, metrica]
            fila[f"{metrica}_version"] = busqueda.loc[version, metrica]
        por_pareja.append(fila)
    por_pareja = pd.DataFrame(por_pareja)

    grupos = [(tipo, grupo) for tipo, grupo in por_pareja.groupby("tipo", sort=False)] + [("todas", por_pareja)]
    por_tipo = []
    for tipo, grupo in grupos:
        fila = {"tipo": tipo, "parejas": len(grupo),
                "aciertos_original": de(pd.Series(sum((aciertos[o] for o in grupo["original"]), []))),
                "aciertos_version": de(pd.Series(sum((aciertos[v] for v in grupo["version"]), [])))}
        for metrica in BUSQUEDA:
            medibles = grupo[[f"{metrica}_original", f"{metrica}_version"]].dropna()
            fila[f"{metrica}_parejas"] = len(medibles)
            fila[f"{metrica}_original"] = medibles[f"{metrica}_original"].mean() if len(medibles) else None
            fila[f"{metrica}_version"] = medibles[f"{metrica}_version"].mean() if len(medibles) else None
            fila[f"{metrica}_caida"] = (fila[f"{metrica}_original"] - fila[f"{metrica}_version"]
                                        if len(medibles) else None)
        por_tipo.append(fila)
    return pd.DataFrame(por_tipo), por_pareja


def celda(original, version, caida=None) -> str:
    """«original → versión», con la caída si la hay. Una raya si no se puede medir."""
    if pd.isna(original) or pd.isna(version):
        return "—"
    texto = f"{original:.2f} → {version:.2f}"
    return texto if caida is None else f"{texto} (caída {caida:.2f})"


def markdown_caida(por_tipo: pd.DataFrame, por_pareja: pd.DataFrame, corridas: int, k: int) -> str:
    """El reporte: la caída por tipo de cambio arriba y el detalle de cada pareja abajo."""
    filas_tipo = [{"tipo": f["tipo"], "parejas": f["parejas"],
                   "aciertos": f"{f['aciertos_original']} → {f['aciertos_version']}",
                   **{m: celda(f[f"{m}_original"], f[f"{m}_version"], f[f"{m}_caida"]) for m in BUSQUEDA}}
                  for f in por_tipo.to_dict("records")]
    filas_pareja = [{"tipo": f["tipo"], "original": f["original"], "version": f["version"],
                     "aciertos": f"{f['aciertos_original']} → {f['aciertos_version']}",
                     **{m: celda(f[f"{m}_original"], f[f"{m}_version"]) for m in BUSQUEDA}}
                    for f in por_pareja.to_dict("records")]
    nombres = {m: nombre.replace("@k", f"@{k}") for m, nombre in BUSQUEDA.items()}
    sin_medir = por_pareja[["context_recall_original", "context_recall_version"]].isna().any(axis=1)
    sin_context_recall = ", ".join(por_pareja.loc[sin_medir, "original"])
    return "\n".join([
        "# Robustez: la pregunta original contra su versión cambiada", "",
        "Se genera con `uv run python -m scripts.comparar_robustez`.", "",
        f"- **Aciertos:** los de las {corridas} corridas del sistema completo, original → versión.",
        f"- **Búsqueda:** la búsqueda sola (híbrida con re-ranking, {k} fragmentos), con la pregunta tal cual.",
        "  Original → versión, y la caída: lo que da la original menos lo que da la versión. 0 quiere decir que el",
        "  cambio no afectó.",
        "- **Context recall:** solo en las parejas donde sus frases de evidencia se pueden medir"
        + (f" (no se puede en {sin_context_recall} y sus versiones)." if sin_context_recall else "."),
        "", "## Por tipo de cambio", "",
        *tabla_md(filas_tipo, {"tipo": "Tipo", "parejas": "Parejas", "aciertos": "Aciertos", **nombres}),
        "", "## Por pareja", "",
        *tabla_md(filas_pareja, {"tipo": "Tipo", "original": "Original", "version": "Versión", "aciertos": "Aciertos",
                                 **nombres}),
        "",
    ])
