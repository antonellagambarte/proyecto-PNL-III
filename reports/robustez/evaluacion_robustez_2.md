# Evaluación: robustez_2

Se genera con `uv run python -m scripts.evaluar_sistema`. Una fila por pregunta en `evaluacion_robustez_2.csv`.

- **p50 y p95:** mediana y percentil 95.
- **Acierto:** en las de opciones, elegir la correcta. En las libres, que la respuesta traiga el dato clave (`clave` en el archivo de preguntas).
- **Tutor solo:** el borrador de la primera vuelta, antes del verificador. Muestra cuántas habría acertado el sistema sin verificador.
- **Semantic similarity:** coseno entre los embeddings de la respuesta y de la esperada, con el modelo de la búsqueda.
- **Costo:** con los precios de `configs/config.yaml`, sin el descuento de OpenAI por caché. El costo real puede ser algo menor.

## Totales

| Medida | Valor |
|---|---|
| Preguntas de | robustez |
| Candidatos | 20 |
| Fragmentos | 5 |
| Preguntas | 16 |
| Aciertos | 16 de 16 |
| Aciertos con opciones | 0 de 0 |
| Aciertos libres (dato clave) | 16 de 16 |
| Aciertos del tutor solo | 16 de 16 |
| Cita la página esperada | 15 de 16 |
| Sin respaldo | 0 |
| Con 2 vueltas | 0 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.88 |
| Segundos p50 | 6.6 |
| Segundos p95 | 7.7 |
| Tutor p50 (s) | 4.6 |
| Verificador p50 (s) | 1.6 |
| Tokens de entrada (promedio) | 5651 |
| Tokens de salida (promedio) | 247 |
| Costo por pregunta (promedio, US$) | 0.00069 |
| Costo total (US$) | 0.011 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| original | 8 | 8 de 8 | 8 de 8 |
| con errores | 2 | 2 de 2 | 2 de 2 |
| paráfrasis | 2 | 2 de 2 | 2 de 2 |
| corta | 2 | 2 de 2 | 2 de 2 |
| larga | 2 | 2 de 2 | 2 de 2 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| robustez-01 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 6.73 | 5778 | 161 | 0.000658 |
| robustez-02 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.859 | 6.85 | 5760 | 405 | 0.000779 |
| robustez-03 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.892 | 6.65 | 5676 | 308 | 0.000722 |
| robustez-04 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.893 | 6.65 | 5649 | 268 | 0.000699 |
| robustez-05 | original | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.863 | 5.14 | 5707 | 158 | 0.00065 |
| robustez-06 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.849 | 6.92 | 5769 | 273 | 0.000713 |
| robustez-07 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.89 | 7.71 | 5632 | 491 | 0.000809 |
| robustez-08 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.868 | 7.78 | 5732 | 463 | 0.000805 |
| robustez-09 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.888 | 5.21 | 5614 | 138 | 0.00063 |
| robustez-10 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 5.73 | 5567 | 142 | 0.000628 |
| robustez-11 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.941 | 6.56 | 5575 | 231 | 0.000673 |
| robustez-12 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.946 | 6.63 | 5469 | 246 | 0.00067 |
| robustez-13 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.858 | 5.55 | 5636 | 173 | 0.00065 |
| robustez-14 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.859 | 5.94 | 5785 | 179 | 0.000668 |
| robustez-15 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.891 | 5.63 | 5501 | 154 | 0.000627 |
| robustez-16 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.868 | 6.24 | 5569 | 157 | 0.000635 |
