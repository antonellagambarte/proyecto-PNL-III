# Evaluación: robustez_3

Se genera con `uv run python -m scripts.evaluar_sistema`. Una fila por pregunta en `evaluacion_robustez_3.csv`.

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
| Semantic similarity (promedio) | 0.89 |
| Segundos p50 | 6.1 |
| Segundos p95 | 7.6 |
| Tutor p50 (s) | 4.4 |
| Verificador p50 (s) | 1.6 |
| Tokens de entrada (promedio) | 5624 |
| Tokens de salida (promedio) | 239 |
| Costo por pregunta (promedio, US$) | 0.00068 |
| Costo total (US$) | 0.0109 |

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
| robustez-01 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 6.24 | 5700 | 154 | 0.000647 |
| robustez-02 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.874 | 6.12 | 5695 | 257 | 0.000698 |
| robustez-03 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.894 | 6.54 | 5672 | 275 | 0.000705 |
| robustez-04 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.891 | 6.77 | 5674 | 300 | 0.000717 |
| robustez-05 | original | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.863 | 5.63 | 5720 | 174 | 0.000659 |
| robustez-06 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.854 | 6.45 | 5768 | 281 | 0.000717 |
| robustez-07 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.886 | 7.27 | 5619 | 454 | 0.000789 |
| robustez-08 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.866 | 8.4 | 5778 | 534 | 0.000845 |
| robustez-09 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.888 | 5.47 | 5611 | 141 | 0.000632 |
| robustez-10 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 5.17 | 5599 | 145 | 0.000632 |
| robustez-11 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.941 | 6.04 | 5574 | 198 | 0.000656 |
| robustez-12 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.939 | 6.38 | 5474 | 264 | 0.000679 |
| robustez-13 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.918 | 5.68 | 5276 | 131 | 0.000593 |
| robustez-14 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.862 | 5.76 | 5744 | 188 | 0.000668 |
| robustez-15 | original | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.866 | 5.34 | 5505 | 160 | 0.00063 |
| robustez-16 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.866 | 5.95 | 5570 | 162 | 0.000638 |
