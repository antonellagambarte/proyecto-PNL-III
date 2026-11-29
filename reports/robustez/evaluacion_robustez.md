# Evaluación: robustez

Se genera con `uv run python -m scripts.evaluar_sistema`. Una fila por pregunta en `evaluacion_robustez.csv`.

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
| Cita la página esperada | 14 de 16 |
| Sin respaldo | 0 |
| Con 2 vueltas | 0 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.88 |
| Segundos p50 | 6.0 |
| Segundos p95 | 8.8 |
| Tutor p50 (s) | 4.4 |
| Verificador p50 (s) | 1.6 |
| Tokens de entrada (promedio) | 5981 |
| Tokens de salida (promedio) | 247 |
| Costo por pregunta (promedio, US$) | 0.00072 |
| Costo total (US$) | 0.0115 |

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
| robustez-01 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.893 | 6.74 | 5781 | 155 | 0.000656 |
| robustez-02 | con errores | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.857 | 6.13 | 5819 | 217 | 0.00069 |
| robustez-03 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.891 | 6.35 | 5672 | 282 | 0.000708 |
| robustez-04 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.89 | 6.5 | 5674 | 295 | 0.000715 |
| robustez-05 | original | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.866 | 6.16 | 5705 | 158 | 0.00065 |
| robustez-06 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.853 | 6.79 | 5743 | 329 | 0.000739 |
| robustez-07 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.883 | 10.45 | 10532 | 500 | 0.001303 |
| robustez-08 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.857 | 8.19 | 5770 | 561 | 0.000857 |
| robustez-09 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.888 | 5.63 | 5614 | 136 | 0.000629 |
| robustez-10 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 5.41 | 5593 | 147 | 0.000633 |
| robustez-11 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.941 | 5.63 | 5582 | 203 | 0.00066 |
| robustez-12 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.943 | 5.84 | 5668 | 245 | 0.000689 |
| robustez-13 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.861 | 5.83 | 5650 | 193 | 0.000661 |
| robustez-14 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.86 | 5.74 | 5790 | 201 | 0.000679 |
| robustez-15 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.884 | 5.52 | 5500 | 155 | 0.000628 |
| robustez-16 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.864 | 5.55 | 5609 | 168 | 0.000645 |
