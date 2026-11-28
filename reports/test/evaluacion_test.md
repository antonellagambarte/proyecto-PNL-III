# Evaluación: test

Se genera con `uv run python -m scripts.evaluar_sistema`. Una fila por pregunta en `evaluacion_test.csv`.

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
| Aciertos | 28 de 29 |
| Aciertos con opciones | 7 de 7 |
| Aciertos libres (dato clave) | 21 de 22 |
| Aciertos del tutor solo | 28 de 29 |
| Cita la página esperada | 22 de 26 |
| Sin respaldo | 0 |
| Con 2 vueltas | 4 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.89 |
| Segundos p50 | 8.3 |
| Segundos p95 | 17.2 |
| Tutor p50 (s) | 5.2 |
| Verificador p50 (s) | 2.5 |
| Tokens de entrada (promedio) | 8617 |
| Tokens de salida (promedio) | 471 |
| Costo por pregunta (promedio, US$) | 0.0011 |
| Costo total (US$) | 0.0329 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| dato | 10 | 10 de 10 | 10 de 10 |
| combinar | 4 | 2 de 3 | 2 de 3 |
| premisa falsa | 4 | 4 de 4 | 4 de 4 |
| no lo dice | 5 | 5 de 5 | 5 de 5 |
| cuestionario | 7 | 7 de 7 | 7 de 7 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.866 | 6.88 | 5505 | 162 | 0.000632 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.881 | 6.4 | 5722 | 195 | 0.00067 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.932 | 5.42 | 5613 | 135 | 0.000629 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.942 | 6.25 | 5488 | 243 | 0.00067 |
| test-05 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.879 | 7.88 | 5724 | 478 | 0.000811 |
| test-06 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.855 | 6.0 | 5340 | 242 | 0.000655 |
| test-07 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.886 | 8.34 | 5635 | 467 | 0.000797 |
| test-08 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.887 | 6.35 | 5660 | 256 | 0.000694 |
| test-09 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.905 | 7.88 | 5274 | 320 | 0.000687 |
| test-10 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.863 | 5.53 | 5671 | 166 | 0.00065 |
| test-11 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.918 | 10.34 | 9103 | 689 | 0.001255 |
| test-12 | combinar | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.902 | 9.21 | 8518 | 569 | 0.001136 |
| test-13 | combinar | libre | — | — | Sí | 2 | — | aprobada | 0.94 | 27.75 | 29238 | 2136 | 0.003992 |
| test-14 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.929 | 10.55 | 11986 | 438 | 0.001418 |
| test-15 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.912 | 17.21 | 15318 | 806 | 0.001935 |
| test-16 | premisa falsa | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.878 | 13.81 | 10271 | 393 | 0.001224 |
| test-17 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.915 | 9.45 | 5596 | 566 | 0.000843 |
| test-18 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.906 | 8.26 | 5546 | 411 | 0.00076 |
| test-19 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.926 | 17.11 | 16970 | 947 | 0.002171 |
| test-20 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.844 | 10.44 | 10535 | 406 | 0.001257 |
| test-21 | no lo dice | libre | Sí | Sí | — | 2 | igual | aprobada | 0.832 | 15.77 | 16724 | 772 | 0.002058 |
| test-22 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.873 | 10.24 | 10555 | 342 | 0.001226 |
| test-23 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 9.75 | 10335 | 331 | 0.001199 |
| test-24 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.902 | 6.94 | 5430 | 257 | 0.000672 |
| test-25 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.86 | 7.08 | 5467 | 329 | 0.000711 |
| test-26 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.851 | 12.49 | 5608 | 1056 | 0.001089 |
| test-27 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.842 | 6.02 | 5339 | 180 | 0.000624 |
| test-28 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.906 | 6.57 | 5690 | 225 | 0.000682 |
| test-29 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.84 | 7.67 | 5549 | 239 | 0.000674 |
| test-30 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 9.75 | 9113 | 363 | 0.001093 |
