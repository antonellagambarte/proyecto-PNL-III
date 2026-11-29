"""Compara cada pregunta original de robustez con su versión cambiada.

Uso, desde la raíz del proyecto, después de evaluar_sistema y evaluar_busqueda con el conjunto robustez:
    uv run python -m scripts.comparar_robustez

Lee de reports/robustez/ todas las corridas del sistema (evaluacion_*.csv) y la búsqueda sola
(busqueda_por_pregunta.csv). Guarda ahí caida.csv, caida_por_pareja.csv y caida.md.
"""

import pandas as pd

from src.common.config import cargar_config, resolver_ruta
from src.common.jsonl import leer_jsonl
from src.rag.evaluators.robustez import caida, markdown_caida
from src.rag.evaluators.sistema import CONJUNTOS


def main() -> None:
    config = cargar_config()
    rutas = config["rutas"]
    reportes = resolver_ruta(rutas["reportes"]) / "robustez"
    preguntas = leer_jsonl(resolver_ruta(rutas["procesados"]) / CONJUNTOS["robustez"])
    corridas = [pd.read_csv(ruta) for ruta in sorted(reportes.glob("evaluacion_*.csv"))]

    # La búsqueda completa, con los mismos fragmentos que recibe el tutor.
    k = config["busqueda"]["k_fragmentos"]
    busqueda = pd.read_csv(reportes / "busqueda_por_pregunta.csv")
    busqueda = busqueda[(busqueda["variante"] == "hibrida_reranking") & (busqueda["k"] == k)]

    por_tipo, por_pareja = caida(preguntas, corridas, busqueda)
    por_tipo.to_csv(reportes / "caida.csv", index=False)
    por_pareja.to_csv(reportes / "caida_por_pareja.csv", index=False)
    (reportes / "caida.md").write_text(markdown_caida(por_tipo, por_pareja, len(corridas), k), encoding="utf-8")
    print(por_tipo.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
