# Revisión a mano del test

La corrección automática compara la opción elegida con la correcta o busca las palabras clave de cada pregunta (`clave` en `data/processed/preguntas_test.jsonl`). Hay respuestas que no puede decidir: las de las tres preguntas sin clave (test-11, test-27 y test-28), que se leen siempre, y las que marcó como incorrectas. Estas son las 11, con lo que se decidió al leerlas. Las respuestas completas están en `respuestas_test.jsonl`, `respuestas_test_2.jsonl` y `respuestas_test_3.jsonl`.

| Pregunta | Corrida | Automática | A mano | Por qué |
|---|---|---|---|---|
| test-09 | test_2 | No | Correcta | Dice distintivo "PRINCIPIANTE" en lugar de cartel, la palabra que busca la clave. |
| test-11 | test | Sin clave | Correcta | Explica las tres distancias y los factores de cada una. Entre los del frenado no nombra la velocidad ni el peso. |
| test-11 | test_2 | Sin clave | Correcta | Explica las tres distancias y los factores de cada una. No nombra el peso. |
| test-11 | test_3 | Sin clave | Correcta | Explica las tres distancias y los factores de cada una. |
| test-27 | test | Sin clave | Correcta | Presenta los límites de velocidad según la vía. |
| test-27 | test_2 | Sin clave | Correcta | Presenta los límites de velocidad según la vía. |
| test-27 | test_3 | Sin clave | Correcta | Presenta los límites de velocidad según la vía. |
| test-28 | test | Sin clave | Correcta | Presenta la duración según la edad. |
| test-28 | test_2 | Sin clave | Incompleta | Da la duración de los 18 años en adelante, pero para los menores de 18 no dice cuánto dura. |
| test-28 | test_3 | Sin clave | Correcta | Presenta la duración según la edad. |
| test-30 | test_3 | No | Correcta | Dice que no hay que avanzar y aclara que el manual no trae el monto de la multa, con palabras que no están en la clave. |

| Corrida | Automática | Con la revisión a mano |
|---|---|---|
| test | 27 de 27 | 30 de 30 |
| test_2 | 26 de 27 | 29 de 30 |
| test_3 | 26 de 27 | 30 de 30 |
