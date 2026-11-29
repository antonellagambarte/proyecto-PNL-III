# Corridas del sistema completo

Cada corrida de `scripts.evaluar_sistema` suma una fila. Sirve para comparar antes y después de un cambio en `configs/config.yaml`.

- **p50 y p95:** mediana y percentil 95.
- **Acierto:** en las de opciones, elegir la correcta. En las libres, que la respuesta traiga el dato clave (`clave` en el archivo de preguntas).
- **Tutor solo:** el borrador de la primera vuelta, antes del verificador. Muestra cuántas habría acertado el sistema sin verificador.
- **Semantic similarity:** coseno entre los embeddings de la respuesta y de la esperada, con el modelo de la búsqueda.
- **Costo:** con los precios de `configs/config.yaml`, sin el descuento de OpenAI por caché. El costo real puede ser algo menor.

| Corrida | Preguntas de | Candidatos | Fragmentos | Preguntas | Aciertos | Aciertos con opciones | Aciertos libres (dato clave) | Aciertos del tutor solo | Cita la página esperada | Sin respaldo | Con 2 vueltas | La 2.ª vuelta arregló / arruinó | Semantic similarity (promedio) | Segundos p50 | Segundos p95 | Tutor p50 (s) | Verificador p50 (s) | Tokens de entrada (promedio) | Tokens de salida (promedio) | Costo por pregunta (promedio, US$) | Costo total (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | test | 20 | 5 | 30 | 27 de 27 | 6 de 6 | 21 de 21 | 27 de 27 | 24 de 27 | 0 | 2 | 0 / 0 | 0.9 | 8.0 | 14.1 | 5.1 | 2.3 | 7831 | 456 | 0.00101 | 0.0303 |
| test_2 | test | 20 | 5 | 30 | 26 de 27 | 6 de 6 | 20 de 21 | 26 de 27 | 23 de 27 | 0 | 4 | 0 / 0 | 0.9 | 8.0 | 15.8 | 5.4 | 2.2 | 8861 | 486 | 0.00113 | 0.0339 |
| test_3 | test | 20 | 5 | 30 | 26 de 27 | 6 de 6 | 20 de 21 | 26 de 27 | 23 de 27 | 0 | 2 | 0 / 0 | 0.9 | 8.9 | 14.4 | 6.6 | 2.5 | 8906 | 490 | 0.00114 | 0.0341 |
