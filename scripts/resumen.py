"""Junta en reports/README.md las mediciones de la búsqueda con práctica, test y robustez.

Uso, desde la raíz del proyecto, después de evaluar_busqueda con cada conjunto y comparar_robustez:
    uv run python -m scripts.resumen

Lee las tablas de reports/ y las preguntas de data/processed/. No vuelve a buscar ni llama al LLM,
así que no cambia ningún número. GitHub muestra el README.md debajo de los archivos de la carpeta.
"""

import pandas as pd

from src.common.config import cargar_config, resolver_ruta
from src.common.jsonl import leer_jsonl
from src.rag.evaluators.resumen import tabla_preguntas, tabla_robustez, tabla_variantes
from src.rag.evaluators.sistema import CONJUNTOS

ARCHIVOS = """## Qué hay en cada carpeta

En `practica/`, `test/` y `robustez/`:

- `busqueda_promedios.csv`: los promedios de cada variante, con k = 5 y k = 10.
- `busqueda_por_pregunta.csv`: una fila por pregunta, variante y k.
- `busqueda_tiempos.csv`: los segundos por búsqueda de cada variante (p50 y p95).
- `busqueda_evidencias.csv`: qué frases de evidencia se pueden medir en el context recall.
- `busqueda_tamanos.csv` (solo práctica): la búsqueda del sistema con distintas cantidades de candidatos y fragmentos.
- `evaluacion_<configuración>.md` y `.csv`: cada corrida del sistema completo, el resumen y una fila por pregunta. `_2` y `_3` son la segunda y la tercera corrida.
- `respuestas_<configuración>.jsonl`: las respuestas de cada corrida, con su registro.
- `juez_<configuración>.md` y `.csv`: Answer Relevancy y Faithfulness.
- `corridas.md`: una fila por corrida, para comparar configuraciones.

Además:

- `robustez/caida.md`, `caida.csv` y `caida_por_pareja.csv`: la pregunta original contra su versión cambiada, por tipo de cambio y por pareja.
- `ataques.md` y `ataques.csv`: las preguntas de ataque y fuera de tema.
- `figuras/`: las figuras 2 y 3 del informe (`scripts.graficos`).
"""


def main() -> None:
    config = cargar_config()
    rutas = config["rutas"]
    reportes = resolver_ruta(rutas["reportes"])
    k = config["busqueda"]["k_fragmentos"]

    partes = [
        "# Mediciones de la búsqueda\n",
        "Se genera con `uv run python -m scripts.resumen`, a partir de las tablas de cada carpeta. "
        f"Todas las métricas son con los {k} primeros fragmentos, los que recibe el tutor.\n",
        "- **Con alguna página correcta:** en cuántas preguntas al menos uno de los fragmentos es de una página correcta.",
        "- **Context recall:** una raya si la pregunta no tiene frases de evidencia que se puedan medir.",
        "- **Fusión con re-ranker** es la búsqueda del sistema.\n",
    ]
    for conjunto, titulo in (("practica", "Práctica"), ("test", "Test")):
        carpeta = reportes / conjunto
        preguntas = leer_jsonl(resolver_ruta(rutas["procesados"]) / CONJUNTOS[conjunto])
        promedios = pd.read_csv(carpeta / "busqueda_promedios.csv")
        por_pregunta = pd.read_csv(carpeta / "busqueda_por_pregunta.csv")
        promedios, por_pregunta = promedios[promedios["k"] == k], por_pregunta[por_pregunta["k"] == k]
        sin_paginas = len(preguntas) - por_pregunta["id"].nunique()
        aclaracion = f", sin las {sin_paginas} que el manual no responde" if sin_paginas else ""
        partes += [
            f"## {titulo}: {por_pregunta['id'].nunique()} preguntas{aclaracion}\n",
            tabla_variantes(promedios, por_pregunta, pd.read_csv(carpeta / "busqueda_tiempos.csv")) + "\n",
            "Cada pregunta, con la búsqueda del sistema:\n",
            tabla_preguntas(por_pregunta, {p["id"]: p["pregunta"] for p in preguntas}) + "\n",
        ]
    partes += [
        "## Robustez\n",
        "Cada métrica de la pregunta original → la de su versión cambiada, promediando las parejas de cada tipo. "
        "Aciertos son los del sistema completo en sus 3 corridas, y el resto, los de la búsqueda del sistema.\n",
        tabla_robustez(pd.read_csv(reportes / "robustez" / "caida.csv")) + "\n",
        ARCHIVOS,
    ]
    (reportes / "README.md").write_text("\n".join(partes), encoding="utf-8")
    print(f"Listo: {reportes / 'README.md'}")


if __name__ == "__main__":
    main()
