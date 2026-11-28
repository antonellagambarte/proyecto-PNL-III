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
| Aciertos | 28 de 29 |
| Aciertos con opciones | 7 de 7 |
| Aciertos libres (dato clave) | 21 de 22 |
| Aciertos del tutor solo | 28 de 29 |
| Cita la página esperada | 22 de 26 |
| Sin respaldo | 0 |
| Con 2 vueltas | 1 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.89 |
| Segundos p50 | 7.6 |
| Segundos p95 | 14.7 |
| Tutor p50 (s) | 5.3 |
| Verificador p50 (s) | 2.4 |
| Tokens de entrada (promedio) | 7634 |
| Tokens de salida (promedio) | 415 |
| Costo por pregunta (promedio, US$) | 0.00097 |
| Costo total (US$) | 0.0291 |

## Por tipo de pregunta

| Tipo | Preguntas | Aciertos | Tutor solo |
|---|---|---|---|
| dato | 10 | 10 de 10 | 10 de 10 |
| combinar | 4 | 3 de 3 | 3 de 3 |
| premisa falsa | 4 | 3 de 4 | 3 de 4 |
| no lo dice | 5 | 5 de 5 | 5 de 5 |
| cuestionario | 7 | 7 de 7 | 7 de 7 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.884 | 6.23 | 5500 | 155 | 0.000628 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 6.13 | 5702 | 157 | 0.000649 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.883 | 5.84 | 5614 | 183 | 0.000653 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.941 | 6.24 | 5690 | 252 | 0.000695 |
| test-05 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.879 | 9.63 | 5723 | 564 | 0.000854 |
| test-06 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.853 | 6.81 | 5757 | 235 | 0.000693 |
| test-07 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.897 | 11.65 | 11224 | 629 | 0.001437 |
| test-08 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.89 | 7.35 | 5670 | 298 | 0.000716 |
| test-09 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.905 | 7.47 | 5620 | 305 | 0.000714 |
| test-10 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.864 | 6.98 | 5705 | 157 | 0.000649 |
| test-11 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.917 | 13.32 | 11101 | 815 | 0.001518 |
| test-12 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 9.98 | 5570 | 647 | 0.00088 |
| test-13 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.936 | 15.8 | 11400 | 956 | 0.001618 |
| test-14 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.933 | 9.32 | 11480 | 337 | 0.001316 |
| test-15 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.917 | 6.42 | 5221 | 333 | 0.000689 |
| test-16 | premisa falsa | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.902 | 10.27 | 10547 | 370 | 0.00124 |
| test-17 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.897 | 7.78 | 5618 | 425 | 0.000774 |
| test-18 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.909 | 9.02 | 5557 | 542 | 0.000827 |
| test-19 | no lo dice | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.919 | 10.85 | 10563 | 430 | 0.001271 |
| test-20 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.879 | 10.85 | 10595 | 348 | 0.001234 |
| test-21 | no lo dice | libre | Sí | Sí | — | 2 | igual | aprobada | 0.833 | 20.89 | 20162 | 1348 | 0.00269 |
| test-22 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.873 | 9.43 | 9979 | 304 | 0.00115 |
| test-23 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 9.82 | 10203 | 367 | 0.001204 |
| test-24 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.883 | 5.79 | 5420 | 241 | 0.000663 |
| test-25 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.856 | 7.22 | 5513 | 379 | 0.000741 |
| test-26 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.842 | 10.34 | 5702 | 723 | 0.000932 |
| test-27 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.837 | 6.35 | 5600 | 193 | 0.000656 |
| test-28 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.909 | 5.58 | 5677 | 220 | 0.000678 |
| test-29 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.848 | 6.08 | 5541 | 251 | 0.00068 |
| test-30 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 5.88 | 5379 | 284 | 0.00068 |
