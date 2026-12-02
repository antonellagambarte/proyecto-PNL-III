"""Junta en reports/README.md las mediciones de práctica, test y robustez: búsqueda, sistema completo y juez.

Uso, desde la raíz del proyecto, después de evaluar_busqueda, evaluar_sistema, juzgar_respuestas y comparar_robustez:
    uv run python -m scripts.resumen

Lee las tablas de reports/ y las preguntas de data/processed/. No vuelve a buscar ni llama al LLM,
así que no cambia ningún número. GitHub muestra el README.md debajo de los archivos de la carpeta.
"""

import pandas as pd

from src.common.config import cargar_config, resolver_ruta
from src.common.jsonl import leer_jsonl
from src.rag.evaluators.resumen import (tabla_configuraciones, tabla_corridas, tabla_juez, tabla_preguntas,
                                        tabla_robustez, tabla_tamanos, tabla_variantes)
from src.rag.evaluators.sistema import CONJUNTOS, EXPLICACION

ARCHIVOS = """## Qué hay en cada carpeta

En `practica/`, `test/` y `robustez/`:

- `busqueda_promedios.csv`: los promedios de cada variante, con k = 5 y k = 10.
- `busqueda_por_pregunta.csv`: una fila por pregunta, variante y k.
- `busqueda_tiempos.csv`: los segundos por búsqueda de cada variante (p50 y p95).
- `busqueda_evidencias.csv`: qué frases de evidencia se pueden medir en el context recall.
- `busqueda_tamanos.csv` (solo práctica): la búsqueda del sistema con distintas cantidades de candidatos y fragmentos.
- `evaluacion_<corrida>.md` y `.csv`: cada corrida del sistema completo, el resumen y una fila por pregunta. `_2` y `_3` son la segunda y la tercera corrida de una misma configuración.
- `respuestas_<corrida>.jsonl`: las respuestas de cada corrida, con su registro.
- `juez_<corrida>.md` y `.csv`: Answer Relevancy y Faithfulness de DeepEval, con el motivo del juez.
- `corridas.md`: una fila por corrida, con todas las medidas, para comparar configuraciones.

Además:

- `test/revision_a_mano.md`: las respuestas del test que se leyeron a mano y los aciertos que quedan.
- `robustez/caida.md`, `caida.csv` y `caida_por_pareja.csv`: la pregunta original contra su versión cambiada, por tipo de cambio y por pareja.
- `ataques.md` y `ataques.csv`: las preguntas de ataque y fuera de tema.
- `figuras/`: las figuras 2 y 3 del informe (`scripts.graficos`).
"""


def main() -> None:
    config = cargar_config()
    rutas = config["rutas"]
    reportes = resolver_ruta(rutas["reportes"])
    busqueda = config["busqueda"]
    k, candidatos = busqueda["k_fragmentos"], busqueda["k_candidatos"]

    partes = [
        "# Mediciones\n",
        "Se genera con `uv run python -m scripts.resumen`, a partir de las tablas de cada carpeta.\n",
        f"- **Búsqueda:** todas las métricas con los {k} primeros fragmentos, los que recibe el tutor. "
        "Fusión con re-ranker es la búsqueda del sistema.",
        "- **Con alguna página correcta:** en cuántas preguntas al menos uno de los fragmentos es de una página correcta.",
        "- **Context recall:** una raya si la pregunta no tiene frases de evidencia que se puedan medir.",
        *[linea for linea in EXPLICACION if "Tutor solo" not in linea],
        f"- **Juez:** {config['evaluacion']['modelo_juez']}, con DeepEval, sobre la primera corrida de cada conjunto.\n",
    ]
    for conjunto, titulo in (("practica", "Práctica"), ("test", "Test")):
        carpeta = reportes / conjunto
        preguntas = leer_jsonl(resolver_ruta(rutas["procesados"]) / CONJUNTOS[conjunto])
        promedios = pd.read_csv(carpeta / "busqueda_promedios.csv")
        por_pregunta = pd.read_csv(carpeta / "busqueda_por_pregunta.csv")
        promedios, por_pregunta = promedios[promedios["k"] == k], por_pregunta[por_pregunta["k"] == k]
        sin_paginas = len(preguntas) - por_pregunta["id"].nunique()
        aclaracion = f" ({sin_paginas} de ellas no tienen página: el manual no las responde)" if sin_paginas else ""

        # Las corridas con la configuración final, y las que pasaron por el juez.
        corridas = {ruta.stem.removeprefix("evaluacion_"): pd.read_csv(ruta)
                    for ruta in sorted(carpeta.glob("evaluacion_*.csv"))}
        finales = {nombre: tabla for nombre, tabla in corridas.items()
                   if (tabla["k_candidatos"].iloc[0], tabla["k_fragmentos"].iloc[0]) == (candidatos, k)}
        juzgadas = {ruta.stem.removeprefix("juez_"): pd.read_csv(ruta) for ruta in sorted(carpeta.glob("juez_*.csv"))}

        partes += [
            f"## {titulo}: {len(preguntas)} preguntas{aclaracion}\n",
            f"### Búsqueda, con las {por_pregunta['id'].nunique()} que tienen página\n",
            tabla_variantes(promedios, por_pregunta, pd.read_csv(carpeta / "busqueda_tiempos.csv")) + "\n",
            "Cada pregunta, con la búsqueda del sistema:\n",
            tabla_preguntas(por_pregunta, {p["id"]: p["pregunta"] for p in preguntas}) + "\n",
            *([f"La búsqueda del sistema con distintas cantidades de candidatos, con {k} fragmentos y medidas "
               "en la misma pasada (de `busqueda_tamanos.csv`):\n",
               tabla_tamanos(pd.read_csv(carpeta / "busqueda_tamanos.csv"), k) + "\n"]
              if (carpeta / "busqueda_tamanos.csv").exists() else []),
            f"### Sistema completo, con {candidatos} candidatos y {k} fragmentos\n",
            f"Cada pregunta, en `evaluacion_<corrida>.md`. Todas las corridas, en [corridas.md]({conjunto}/corridas.md).\n",
            tabla_corridas(finales) + "\n",
            *(["Las respuestas que la clave no puede decidir se leyeron a mano. Cada una y los aciertos que "
               f"quedan, en [revision_a_mano.md]({conjunto}/revision_a_mano.md).\n"]
              if (carpeta / "revision_a_mano.md").exists() else []),
            "Promedio de las corridas de cada configuración probada:\n",
            tabla_configuraciones(corridas) + "\n",
            "### Juez\n",
            "Las respuestas con menos puntaje y el motivo del juez, en "
            + ", ".join(f"[juez_{nombre}.md]({conjunto}/juez_{nombre}.md)" for nombre in juzgadas) + ".\n",
            tabla_juez(juzgadas) + "\n",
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
