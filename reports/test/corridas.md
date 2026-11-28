# Corridas del sistema completo

Cada corrida de `scripts.evaluar_sistema` suma una fila. Sirve para comparar antes y después de un cambio en `configs/config.yaml`.

- **p50 y p95:** mediana y percentil 95.
- **Acierto:** en las de opciones, elegir la correcta. En las libres, que la respuesta traiga el dato clave (`clave` en el archivo de preguntas).
- **Tutor solo:** el borrador de la primera vuelta, antes del verificador. Muestra cuántas habría acertado el sistema sin verificador.
- **Semantic similarity:** coseno entre los embeddings de la respuesta y de la esperada, con el modelo de la búsqueda.
- **Costo:** con los precios de `configs/config.yaml`, sin el descuento de OpenAI por caché. El costo real puede ser algo menor.

| Corrida | Preguntas de | Candidatos | Fragmentos | Preguntas | Aciertos | Aciertos con opciones | Aciertos libres (dato clave) | Aciertos del tutor solo | Cita la página esperada | Sin respaldo | Con 2 vueltas | La 2.ª vuelta arregló / arruinó | Semantic similarity (promedio) | Segundos p50 | Segundos p95 | Tutor p50 (s) | Verificador p50 (s) | Tokens de entrada (promedio) | Tokens de salida (promedio) | Costo por pregunta (promedio, US$) | Costo total (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | test | 20 | 5 | 30 | 28 de 29 | 7 de 7 | 21 de 22 | 28 de 29 | 22 de 26 | 0 | 4 | 0 / 0 | 0.89 | 8.3 | 17.2 | 5.2 | 2.5 | 8617 | 471 | 0.0011 | 0.0329 |
| test_2 | test | 20 | 5 | 30 | 28 de 29 | 7 de 7 | 21 de 22 | 28 de 29 | 22 de 26 | 0 | 1 | 0 / 0 | 0.89 | 7.6 | 14.7 | 5.3 | 2.4 | 7634 | 415 | 0.00097 | 0.0291 |
| test_3 | test | 20 | 5 | 30 | 28 de 29 | 7 de 7 | 21 de 22 | 28 de 29 | 22 de 26 | 0 | 2 | 0 / 0 | 0.89 | 7.7 | 18.3 | 5.3 | 1.9 | 7990 | 465 | 0.00103 | 0.0309 |
