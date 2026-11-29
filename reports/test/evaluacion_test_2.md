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
| Aciertos con opciones | 5 de 5 |
| Aciertos libres (dato clave) | 21 de 22 |
| Aciertos del tutor solo | 26 de 27 |
| Cita la página esperada | 25 de 28 |
| Sin respaldo | 0 |
| Con 2 vueltas | 4 |
| La 2.ª vuelta arregló / arruinó | 0 / 0 |
| Semantic similarity (promedio) | 0.9 |
| Segundos p50 | 8.3 |
| Segundos p95 | 18.2 |
| Tutor p50 (s) | 6.1 |
| Verificador p50 (s) | 2.5 |
| Tokens de entrada (promedio) | 8961 |
| Tokens de salida (promedio) | 507 |
| Costo por pregunta (promedio, US$) | 0.00115 |
| Costo total (US$) | 0.0345 |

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
| parcialmente respondible | 2 | 1 de 2 | 1 de 2 |

## Por pregunta

| Id | Tipo | Forma | ¿Acertó? | Tutor solo | ¿Citó la página? | Vueltas | 2.ª vuelta | Veredicto | Semantic similarity | Segundos | Tokens de entrada | Tokens de salida | Costo (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test-01 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.864 | 7.98 | 5508 | 161 | 0.000631 |
| test-02 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.931 | 7.15 | 5730 | 237 | 0.000691 |
| test-03 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.89 | 11.36 | 10868 | 533 | 0.001353 |
| test-04 | dato | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.887 | 8.91 | 5674 | 325 | 0.00073 |
| test-05 | dato | libre | Sí | Sí | **No** | 1 | — | aprobada | 0.866 | 5.93 | 5705 | 153 | 0.000647 |
| test-06 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.916 | 16.9 | 12762 | 908 | 0.00173 |
| test-07 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.89 | 12.9 | 11490 | 577 | 0.001437 |
| test-08 | combinar | libre | — | — | Sí | 1 | — | aprobada | 0.955 | 17.61 | 10834 | 1015 | 0.001591 |
| test-09 | combinar | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.93 | 11.84 | 12267 | 366 | 0.00141 |
| test-10 | premisa falsa | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.915 | 15.51 | 15141 | 697 | 0.001863 |
| test-11 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.954 | 11.46 | 10495 | 392 | 0.001246 |
| test-12 | premisa falsa | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.913 | 8.09 | 5444 | 431 | 0.00076 |
| test-13 | no lo dice | libre | Sí | Sí | Sí | 2 | igual | aprobada | 0.874 | 18.43 | 16316 | 943 | 0.002103 |
| test-14 | no lo dice | libre | Sí | Sí | — | 2 | igual | aprobada | 0.824 | 20.48 | 24631 | 830 | 0.002878 |
| test-15 | no lo dice | libre | Sí | Sí | — | 1 | — | aprobada | 0.921 | 12.49 | 10699 | 407 | 0.001273 |
| test-16 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.899 | 6.56 | 5693 | 238 | 0.000688 |
| test-17 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.834 | 13.82 | 5721 | 985 | 0.001065 |
| test-18 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.838 | 7.16 | 5321 | 263 | 0.000664 |
| test-19 | cuestionario | opciones | Sí | Sí | **No** | 1 | — | aprobada | 0.896 | 7.07 | 5689 | 296 | 0.000717 |
| test-20 | cuestionario | opciones | Sí | Sí | Sí | 1 | — | aprobada | 0.887 | 7.98 | 5606 | 336 | 0.000729 |
| test-21 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.858 | 7.47 | 5776 | 310 | 0.000733 |
| test-22 | con errores | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.893 | 8.19 | 5675 | 304 | 0.000719 |
| test-23 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.853 | 6.86 | 5725 | 282 | 0.000714 |
| test-24 | paráfrasis | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.858 | 7.88 | 5776 | 515 | 0.000835 |
| test-25 | corta | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.877 | 5.74 | 5563 | 145 | 0.000629 |
| test-26 | larga | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.868 | 6.75 | 5717 | 177 | 0.00066 |
| test-27 | ambigua | libre | — | — | Sí | 2 | — | aprobada | 0.946 | 17.98 | 16292 | 1761 | 0.00251 |
| test-28 | ambigua | libre | — | — | Sí | 1 | — | aprobada | 0.953 | 7.92 | 6235 | 512 | 0.000879 |
| test-29 | parcialmente respondible | libre | **No** | **No** | Sí | 1 | — | aprobada | 0.941 | 10.34 | 12403 | 652 | 0.001566 |
| test-30 | parcialmente respondible | libre | Sí | Sí | Sí | 1 | — | aprobada | 0.968 | 8.5 | 8078 | 473 | 0.001044 |
