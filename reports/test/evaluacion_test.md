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
| Aciertos con opciones | 6 de 6 |
| Aciertos libres (dato clave) | 21 de 21 |
| Aciertos del tutor solo | 27 de 27 |
| Cita la página esperada | 24 de 27 |
| Sin respaldo | 0 |
| Con 2 vueltas | 2 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.9 |
| Segundos p50 | 8.0 |
| Segundos p95 | 14.1 |
| Tutor p50 (s) | 5.1 |
| Verificador p50 (s) | 2.3 |
| Tokens de entrada (promedio) | 7831 |
| Tokens de salida (promedio) | 456 |
| Costo por pregunta (promedio, US$) | 0.00101 |
| Costo total (US$) | 0.0303 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| dato | 8 | 8 de 8 | 8 de 8 |
| combinar | 4 | 3 de 3 | 3 de 3 |
| premisa falsa | 4 | 4 de 4 | 4 de 4 |
| no lo dice | 4 | 4 de 4 | 4 de 4 |
| cuestionario | 6 | 6 de 6 | 6 de 6 |
| ambigua | 2 | 0 de 0 | 0 de 0 |
| parcialmente respondible | 2 | 2 de 2 | 2 de 2 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.864 | 8.07 | 5508 | 163 | 0.000632 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.888 | 6.53 | 5660 | 149 | 0.000641 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.932 | 5.94 | 5613 | 127 | 0.000625 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.932 | 6.6 | 5732 | 256 | 0.000701 |
| test-05 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.887 | 7.54 | 5667 | 523 | 0.000828 |
| test-06 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.882 | 6.03 | 5672 | 268 | 0.000701 |
| test-07 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.889 | 6.14 | 5292 | 160 | 0.000609 |
| test-08 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.864 | 5.77 | 5705 | 192 | 0.000666 |
| test-09 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.919 | 11.02 | 12583 | 677 | 0.001597 |
| test-10 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.89 | 10.85 | 11076 | 585 | 0.0014 |
| test-11 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.946 | 15.04 | 10423 | 1161 | 0.001623 |
| test-12 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.931 | 7.89 | 5893 | 385 | 0.000782 |
| test-13 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.917 | 6.05 | 5207 | 317 | 0.000679 |
| test-14 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.96 | 8.97 | 10455 | 391 | 0.001241 |
| test-15 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.887 | 9.61 | 5633 | 758 | 0.000942 |
| test-16 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.908 | 16.14 | 14891 | 1132 | 0.002055 |
| test-17 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.92 | 12.91 | 15653 | 658 | 0.001894 |
| test-18 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.879 | 9.44 | 10457 | 380 | 0.001236 |
| test-19 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.828 | 11.54 | 11866 | 692 | 0.001533 |
| test-20 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 9.01 | 10671 | 384 | 0.001259 |
| test-21 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.904 | 5.72 | 5690 | 187 | 0.000663 |
| test-22 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.859 | 6.98 | 5514 | 459 | 0.000781 |
| test-23 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.848 | 8.88 | 5797 | 575 | 0.000867 |
| test-24 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.839 | 6.98 | 5341 | 297 | 0.000683 |
| test-25 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.908 | 5.79 | 5677 | 215 | 0.000675 |
| test-26 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 6.27 | 5564 | 308 | 0.00071 |
| test-27 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.943 | 9.93 | 5827 | 800 | 0.000983 |
| test-28 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.952 | 7.58 | 5715 | 522 | 0.000833 |
| test-29 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.933 | 12.5 | 12452 | 485 | 0.001488 |
| test-30 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.976 | 9.27 | 7684 | 488 | 0.001012 |
