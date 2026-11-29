# Evaluación: test_3

Se genera con `uv run python -m scripts.evaluar_sistema`. Una fila por pregunta en `evaluacion_test_3.csv`.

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
| Con 2 vueltas | 2 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.9 |
| Segundos p50 | 8.9 |
| Segundos p95 | 14.4 |
| Tutor p50 (s) | 6.6 |
| Verificador p50 (s) | 2.5 |
| Tokens de entrada (promedio) | 8906 |
| Tokens de salida (promedio) | 490 |
| Costo por pregunta (promedio, US$) | 0.00114 |
| Costo total (US$) | 0.0341 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| dato | 8 | 8 de 8 | 8 de 8 |
| combinar | 4 | 3 de 3 | 3 de 3 |
| premisa falsa | 4 | 4 de 4 | 4 de 4 |
| no lo dice | 4 | 4 de 4 | 4 de 4 |
| cuestionario | 6 | 6 de 6 | 6 de 6 |
| ambigua | 2 | 0 de 0 | 0 de 0 |
| parcialmente respondible | 2 | 1 de 2 | 1 de 2 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.881 | 7.25 | 5156 | 154 | 0.000593 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 6.22 | 5709 | 158 | 0.00065 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 5.23 | 5619 | 143 | 0.000633 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.944 | 7.17 | 5568 | 280 | 0.000697 |
| test-05 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.883 | 10.24 | 9780 | 545 | 0.001251 |
| test-06 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.878 | 6.14 | 5654 | 265 | 0.000698 |
| test-07 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.901 | 5.12 | 5600 | 143 | 0.000632 |
| test-08 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.866 | 5.32 | 5704 | 155 | 0.000648 |
| test-09 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.923 | 14.13 | 12324 | 1028 | 0.001746 |
| test-10 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.894 | 9.22 | 8951 | 566 | 0.001178 |
| test-11 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.957 | 14.54 | 10843 | 1126 | 0.001647 |
| test-12 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.929 | 10.24 | 11539 | 403 | 0.001355 |
| test-13 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.911 | 13.62 | 15164 | 688 | 0.00186 |
| test-14 | premisa falsa | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.87 | 9.92 | 10467 | 396 | 0.001245 |
| test-15 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.892 | 14.13 | 10880 | 1037 | 0.001607 |
| test-16 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.907 | 8.3 | 5444 | 559 | 0.000824 |
| test-17 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.924 | 16.79 | 16275 | 939 | 0.002097 |
| test-18 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.879 | 8.81 | 10563 | 345 | 0.001229 |
| test-19 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.828 | 14.23 | 16176 | 919 | 0.002077 |
| test-20 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 11.68 | 15339 | 440 | 0.001754 |
| test-21 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.906 | 9.01 | 11373 | 291 | 0.001283 |
| test-22 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.858 | 6.23 | 5515 | 295 | 0.000699 |
| test-23 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.838 | 8.3 | 5616 | 607 | 0.000865 |
| test-24 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.84 | 7.17 | 5343 | 386 | 0.000727 |
| test-25 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.898 | 6.54 | 5681 | 259 | 0.000698 |
| test-26 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 6.19 | 5375 | 303 | 0.000689 |
| test-27 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.952 | 9.18 | 5842 | 652 | 0.00091 |
| test-28 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.962 | 8.45 | 6220 | 520 | 0.000882 |
| test-29 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.928 | 12.02 | 11465 | 510 | 0.001401 |
| test-30 | parcialmente respondible | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.945 | 11.06 | 11988 | 592 | 0.001495 |
