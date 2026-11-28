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
| Aciertos | 28 de 29 |
| Aciertos con opciones | 7 de 7 |
| Aciertos libres (dato clave) | 21 de 22 |
| Aciertos del tutor solo | 28 de 29 |
| Cita la página esperada | 22 de 26 |
| Sin respaldo | 0 |
| Con 2 vueltas | 2 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.89 |
| Segundos p50 | 7.7 |
| Segundos p95 | 18.3 |
| Tutor p50 (s) | 5.3 |
| Verificador p50 (s) | 1.9 |
| Tokens de entrada (promedio) | 7990 |
| Tokens de salida (promedio) | 465 |
| Costo por pregunta (promedio, US$) | 0.00103 |
| Costo total (US$) | 0.0309 |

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
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.864 | 6.61 | 5504 | 160 | 0.00063 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.857 | 5.56 | 5717 | 189 | 0.000666 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.883 | 4.99 | 5614 | 140 | 0.000631 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.949 | 6.07 | 5484 | 295 | 0.000696 |
| test-05 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.883 | 7.43 | 5444 | 449 | 0.000769 |
| test-06 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.894 | 5.84 | 5314 | 190 | 0.000626 |
| test-07 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.885 | 8.15 | 5630 | 548 | 0.000837 |
| test-08 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.891 | 5.9 | 5679 | 256 | 0.000696 |
| test-09 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.905 | 5.43 | 5289 | 144 | 0.000601 |
| test-10 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.866 | 5.33 | 5706 | 183 | 0.000662 |
| test-11 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.916 | 15.0 | 12327 | 1133 | 0.001799 |
| test-12 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.9 | 7.96 | 5584 | 553 | 0.000835 |
| test-13 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.945 | 17.16 | 16052 | 1088 | 0.002149 |
| test-14 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.932 | 9.74 | 11521 | 471 | 0.001388 |
| test-15 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.905 | 34.6 | 15317 | 1082 | 0.002073 |
| test-16 | premisa falsa | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.917 | 9.62 | 10274 | 375 | 0.001215 |
| test-17 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.892 | 6.9 | 5616 | 444 | 0.000784 |
| test-18 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.915 | 8.04 | 5547 | 443 | 0.000776 |
| test-19 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.913 | 19.27 | 15565 | 1512 | 0.002312 |
| test-20 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.879 | 9.43 | 10156 | 310 | 0.001171 |
| test-21 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.834 | 11.46 | 11352 | 660 | 0.001465 |
| test-22 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.873 | 9.41 | 10212 | 312 | 0.001177 |
| test-23 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 8.56 | 10905 | 322 | 0.001252 |
| test-24 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.906 | 5.03 | 5617 | 176 | 0.00065 |
| test-25 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.856 | 5.3 | 5433 | 320 | 0.000703 |
| test-26 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.849 | 9.98 | 5673 | 1069 | 0.001102 |
| test-27 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.838 | 5.87 | 5330 | 332 | 0.000699 |
| test-28 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.906 | 5.28 | 5688 | 267 | 0.000702 |
| test-29 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.857 | 5.06 | 5631 | 200 | 0.000663 |
| test-30 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.896 | 8.02 | 10511 | 318 | 0.00121 |
