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
| Aciertos | 27 de 27 |
| Aciertos con opciones | 5 de 5 |
| Aciertos libres (dato clave) | 22 de 22 |
| Aciertos del tutor solo | 27 de 27 |
| Cita la página esperada | 23 de 28 |
| Sin respaldo | 0 |
| Con 2 vueltas | 5 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.9 |
| Segundos p50 | 9.9 |
| Segundos p95 | 17.1 |
| Tutor p50 (s) | 7.8 |
| Verificador p50 (s) | 2.5 |
| Tokens de entrada (promedio) | 9149 |
| Tokens de salida (promedio) | 536 |
| Costo por pregunta (promedio, US$) | 0.00118 |
| Costo total (US$) | 0.0355 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| dato | 5 | 5 de 5 | 5 de 5 |
| combinar | 4 | 3 de 3 | 3 de 3 |
| premisa falsa | 3 | 3 de 3 | 3 de 3 |
| no lo dice | 3 | 3 de 3 | 3 de 3 |
| cuestionario | 5 | 5 de 5 | 5 de 5 |
| con errores | 2 | 2 de 2 | 2 de 2 |
| paráfrasis | 2 | 2 de 2 | 2 de 2 |
| corta | 1 | 1 de 1 | 1 de 1 |
| larga | 1 | 1 de 1 | 1 de 1 |
| ambigua | 2 | 0 de 0 | 0 de 0 |
| parcialmente respondible | 2 | 2 de 2 | 2 de 2 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.882 | 10.53 | 5505 | 183 | 0.000642 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.941 | 6.57 | 5574 | 202 | 0.000658 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.893 | 12.38 | 11252 | 558 | 0.001404 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.891 | 7.58 | 5666 | 275 | 0.000704 |
| test-05 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.863 | 6.6 | 5671 | 172 | 0.000653 |
| test-06 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.918 | 17.17 | 12365 | 1324 | 0.001899 |
| test-07 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 12.12 | 10238 | 538 | 0.001293 |
| test-08 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.967 | 17.0 | 10369 | 1078 | 0.001576 |
| test-09 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.924 | 10.08 | 11187 | 417 | 0.001327 |
| test-10 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.91 | 15.76 | 15415 | 889 | 0.001986 |
| test-11 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.955 | 15.03 | 15805 | 810 | 0.001985 |
| test-12 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.912 | 16.59 | 15884 | 1042 | 0.002109 |
| test-13 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.876 | 14.95 | 15889 | 848 | 0.002013 |
| test-14 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.831 | 10.86 | 11376 | 599 | 0.001437 |
| test-15 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 9.36 | 10654 | 337 | 0.001234 |
| test-16 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.899 | 9.81 | 11158 | 320 | 0.001276 |
| test-17 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 9.37 | 5790 | 601 | 0.000879 |
| test-18 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.839 | 7.02 | 5345 | 216 | 0.000642 |
| test-19 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.905 | 7.91 | 5690 | 234 | 0.000686 |
| test-20 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 7.71 | 5375 | 323 | 0.000699 |
| test-21 | con errores | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.859 | 7.31 | 5773 | 287 | 0.000721 |
| test-22 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.891 | 8.18 | 5657 | 295 | 0.000713 |
| test-23 | paráfrasis | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.835 | 7.24 | 5859 | 297 | 0.000734 |
| test-24 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.864 | 9.29 | 5762 | 497 | 0.000825 |
| test-25 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 5.95 | 5567 | 147 | 0.00063 |
| test-26 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.852 | 6.56 | 5793 | 203 | 0.000681 |
| test-27 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.944 | 12.29 | 5838 | 809 | 0.000988 |
| test-28 | ambigua | libre | — | — | Sí | 2 | — | aprobada | 0.931 | 23.66 | 17691 | 1609 | 0.002574 |
| test-29 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.939 | 12.23 | 9870 | 476 | 0.001225 |
| test-30 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.975 | 12.03 | 10457 | 503 | 0.001297 |
