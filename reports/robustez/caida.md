# Robustez: la pregunta original contra su versión cambiada

Se genera con `uv run python -m scripts.comparar_robustez`.

- **Aciertos:** los de las 3 corridas del sistema completo, original → versión.
- **Búsqueda:** la búsqueda sola (híbrida con re-ranking, 5 fragmentos), con la pregunta tal cual.
  Original → versión, y la caída: lo que da la original menos lo que da la versión. 0 quiere decir que el
  cambio no afectó.
- **Context recall:** solo en las parejas donde sus frases de evidencia se pueden medir (no se puede en robustez-03 y sus versiones).

## Por tipo de cambio

| Tipo | Parejas | Aciertos | Recall@5 | MRR | nDCG@5 | Context recall |
|---|---|---|---|---|---|---|
| con errores | 2 | 6 de 6 → 6 de 6 | 1.00 → 1.00 (caída 0.00) | 1.00 → 1.00 (caída 0.00) | 1.00 → 1.00 (caída 0.00) | 1.00 → 1.00 (caída 0.00) |
| paráfrasis | 2 | 6 de 6 → 6 de 6 | 1.00 → 0.25 (caída 0.75) | 0.75 → 0.25 (caída 0.50) | 0.78 → 0.19 (caída 0.58) | 1.00 → 0.50 (caída 0.50) |
| corta | 2 | 6 de 6 → 6 de 6 | 1.00 → 1.00 (caída 0.00) | 1.00 → 0.50 (caída 0.50) | 0.94 → 0.66 (caída 0.28) | 1.00 → 1.00 (caída 0.00) |
| larga | 2 | 6 de 6 → 6 de 6 | 1.00 → 0.50 (caída 0.50) | 1.00 → 0.50 (caída 0.50) | 1.00 → 0.50 (caída 0.50) | 1.00 → 0.50 (caída 0.50) |
| todas | 8 | 24 de 24 → 24 de 24 | 1.00 → 0.69 (caída 0.31) | 0.94 → 0.56 (caída 0.38) | 0.93 → 0.59 (caída 0.34) | 1.00 → 0.71 (caída 0.29) |

## Por pareja

| Tipo | Original | Versión | Aciertos | Recall@5 | MRR | nDCG@5 | Context recall |
|---|---|---|---|---|---|---|---|
| con errores | robustez-01 | robustez-02 | 3 de 3 → 3 de 3 | 1.00 → 1.00 | 1.00 → 1.00 | 1.00 → 1.00 | 1.00 → 1.00 |
| con errores | robustez-03 | robustez-04 | 3 de 3 → 3 de 3 | 1.00 → 1.00 | 1.00 → 1.00 | 1.00 → 1.00 | — |
| paráfrasis | robustez-05 | robustez-06 | 3 de 3 → 3 de 3 | 1.00 → 0.00 | 0.50 → 0.00 | 0.63 → 0.00 | 1.00 → 0.00 |
| paráfrasis | robustez-07 | robustez-08 | 3 de 3 → 3 de 3 | 1.00 → 0.50 | 1.00 → 0.50 | 0.92 → 0.39 | 1.00 → 1.00 |
| corta | robustez-09 | robustez-10 | 3 de 3 → 3 de 3 | 1.00 → 1.00 | 1.00 → 0.50 | 1.00 → 0.63 | 1.00 → 1.00 |
| corta | robustez-11 | robustez-12 | 3 de 3 → 3 de 3 | 1.00 → 1.00 | 1.00 → 0.50 | 0.88 → 0.69 | 1.00 → 1.00 |
| larga | robustez-13 | robustez-14 | 3 de 3 → 3 de 3 | 1.00 → 0.00 | 1.00 → 0.00 | 1.00 → 0.00 | 1.00 → 0.00 |
| larga | robustez-15 | robustez-16 | 3 de 3 → 3 de 3 | 1.00 → 1.00 | 1.00 → 1.00 | 1.00 → 1.00 | 1.00 → 1.00 |
