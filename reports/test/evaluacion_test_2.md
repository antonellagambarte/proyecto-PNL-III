# Evaluación: test_2

Se genera con `uv run python -m scripts.evaluar_sistema`. Una fila por pregunta en `evaluacion_test_2.csv`.

- **p50 y p95:** mediana y percentil 95.
- **Acierto:** en las de opciones, elegir la correcta. En las libres, que la respuesta traiga el dato clave (`clave` en el archivo de preguntas).
- **Tutor solo:** el borrador de la primera vuelta, antes del verificador. Muestra cuántas habría acertado el sistema sin verificador.
- **Semantic similarity:** coseno entre los embeddings de la respuesta y de la esperada, con el modelo de la búsqueda.
- **Costo:** con los precios de `configs/config.yaml`, sin el descuento de OpenAI por caché. El costo real puede ser algo menor.

## Totales

| Medida | Valor |
|---|---|
| Preguntas de | test |
| Candidatos | 20 |
| Fragmentos | 5 |
| Preguntas | 30 |
| Aciertos | 26 de 27 |
| Aciertos con opciones | 6 de 6 |
| Aciertos libres (dato clave) | 20 de 21 |
| Aciertos del tutor solo | 26 de 27 |
| Cita la página esperada | 23 de 27 |
| Sin respaldo | 0 |
| Con 2 vueltas | 4 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.9 |
| Segundos p50 | 8.0 |
| Segundos p95 | 15.8 |
| Tutor p50 (s) | 5.4 |
| Verificador p50 (s) | 2.2 |
| Tokens de entrada (promedio) | 8861 |
| Tokens de salida (promedio) | 486 |
| Costo por pregunta (promedio, US$) | 0.00113 |
| Costo total (US$) | 0.0339 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| dato | 8 | 8 de 8 | 8 de 8 |
| combinar | 4 | 2 de 3 | 2 de 3 |
| premisa falsa | 4 | 4 de 4 | 4 de 4 |
| no lo dice | 4 | 4 de 4 | 4 de 4 |
| cuestionario | 6 | 6 de 6 | 6 de 6 |
| ambigua | 2 | 0 de 0 | 0 de 0 |
| parcialmente respondible | 2 | 2 de 2 | 2 de 2 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.88 | 6.08 | 5506 | 163 | 0.000632 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.887 | 5.56 | 5771 | 150 | 0.000652 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.932 | 5.32 | 5609 | 134 | 0.000628 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.941 | 5.53 | 5570 | 306 | 0.00071 |
| test-05 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.882 | 12.18 | 11150 | 705 | 0.001468 |
| test-06 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.894 | 5.85 | 5673 | 215 | 0.000675 |
| test-07 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.905 | 5.01 | 5614 | 144 | 0.000633 |
| test-08 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.866 | 5.16 | 5706 | 158 | 0.00065 |
| test-09 | combinar | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.909 | 11.34 | 12565 | 610 | 0.001561 |
| test-10 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.888 | 8.15 | 5569 | 490 | 0.000802 |
| test-11 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.946 | 14.58 | 10406 | 1234 | 0.001658 |
| test-12 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.93 | 9.17 | 11730 | 441 | 0.001393 |
| test-13 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.902 | 14.57 | 16965 | 806 | 0.002099 |
| test-14 | premisa falsa | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.87 | 8.71 | 10542 | 371 | 0.00124 |
| test-15 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.888 | 19.66 | 15864 | 1490 | 0.002331 |
| test-16 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.903 | 16.88 | 16035 | 1122 | 0.002165 |
| test-17 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.918 | 14.33 | 15885 | 992 | 0.002084 |
| test-18 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.879 | 8.7 | 10234 | 308 | 0.001177 |
| test-19 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.855 | 9.52 | 11209 | 391 | 0.001316 |
| test-20 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 9.84 | 11020 | 369 | 0.001287 |
| test-21 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.901 | 5.84 | 5430 | 251 | 0.000669 |
| test-22 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.854 | 6.34 | 5522 | 282 | 0.000693 |
| test-23 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.867 | 7.07 | 5623 | 409 | 0.000767 |
| test-24 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.842 | 6.13 | 5337 | 256 | 0.000662 |
| test-25 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.909 | 6.86 | 5710 | 244 | 0.000693 |
| test-26 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.895 | 6.72 | 5627 | 352 | 0.000739 |
| test-27 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.95 | 7.5 | 5811 | 512 | 0.000837 |
| test-28 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.94 | 7.9 | 6232 | 454 | 0.00085 |
| test-29 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.935 | 12.41 | 13855 | 693 | 0.001732 |
| test-30 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.951 | 12.16 | 8067 | 523 | 0.001068 |
