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
| Aciertos | 25 de 27 |
| Aciertos con opciones | 5 de 5 |
| Aciertos libres (dato clave) | 20 de 22 |
| Aciertos del tutor solo | 24 de 27 |
| Cita la página esperada | 25 de 28 |
| Sin respaldo | 0 |
| Con 2 vueltas | 4 |
| La 2.ª vuelta arregló / arruinó | 1 / 0 |
| Semantic similarity (promedio) | 0.9 |
| Segundos p50 | 8.6 |
| Segundos p95 | 17.8 |
| Tutor p50 (s) | 5.5 |
| Verificador p50 (s) | 2.4 |
| Tokens de entrada (promedio) | 8797 |
| Tokens de salida (promedio) | 478 |
| Costo por pregunta (promedio, US$) | 0.00112 |
| Costo total (US$) | 0.0336 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| dato | 5 | 5 de 5 | 5 de 5 |
| combinar | 4 | 3 de 3 | 3 de 3 |
| premisa falsa | 3 | 2 de 3 | 2 de 3 |
| no lo dice | 3 | 3 de 3 | 3 de 3 |
| cuestionario | 5 | 5 de 5 | 4 de 5 |
| con errores | 2 | 2 de 2 | 2 de 2 |
| paráfrasis | 2 | 2 de 2 | 2 de 2 |
| corta | 1 | 1 de 1 | 1 de 1 |
| larga | 1 | 1 de 1 | 1 de 1 |
| ambigua | 2 | 0 de 0 | 0 de 0 |
| parcialmente respondible | 2 | 1 de 2 | 1 de 2 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.884 | 7.15 | 5502 | 156 | 0.000628 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.931 | 6.01 | 5736 | 245 | 0.000696 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.855 | 9.64 | 9797 | 496 | 0.001228 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.895 | 6.96 | 5677 | 343 | 0.000739 |
| test-05 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.863 | 5.27 | 5707 | 159 | 0.00065 |
| test-06 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.918 | 8.55 | 8902 | 564 | 0.001172 |
| test-07 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.897 | 11.06 | 11466 | 651 | 0.001472 |
| test-08 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.955 | 22.42 | 11203 | 1167 | 0.001704 |
| test-09 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.93 | 10.2 | 11760 | 504 | 0.001428 |
| test-10 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.921 | 13.29 | 14906 | 774 | 0.001878 |
| test-11 | premisa falsa | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.939 | 11.37 | 10061 | 525 | 0.001269 |
| test-12 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.892 | 15.4 | 15960 | 1067 | 0.002129 |
| test-13 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.874 | 13.04 | 16122 | 836 | 0.00203 |
| test-14 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.84 | 13.38 | 16130 | 978 | 0.002102 |
| test-15 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.905 | 8.58 | 10676 | 416 | 0.001276 |
| test-16 | cuestionario | opciones | Sí | **No** | Sí | 2 | arreglo | aprobada | 0.882 | 12.1 | 15835 | 431 | 0.001799 |
| test-17 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.904 | 7.32 | 5785 | 474 | 0.000816 |
| test-18 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.838 | 5.56 | 5330 | 291 | 0.000678 |
| test-19 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.897 | 5.7 | 5733 | 292 | 0.000719 |
| test-20 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 6.86 | 5590 | 367 | 0.000742 |
| test-21 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.901 | 5.07 | 5749 | 183 | 0.000666 |
| test-22 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.897 | 19.73 | 5670 | 284 | 0.000709 |
| test-23 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.854 | 5.77 | 5763 | 275 | 0.000714 |
| test-24 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.857 | 7.06 | 5739 | 460 | 0.000804 |
| test-25 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 4.51 | 5591 | 143 | 0.000631 |
| test-26 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.86 | 5.43 | 5721 | 186 | 0.000665 |
| test-27 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.947 | 8.59 | 5881 | 682 | 0.000929 |
| test-28 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.962 | 6.65 | 6228 | 446 | 0.000846 |
| test-29 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.933 | 9.54 | 11810 | 412 | 0.001387 |
| test-30 | parcialmente respondible | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.972 | 8.79 | 7888 | 533 | 0.001055 |
