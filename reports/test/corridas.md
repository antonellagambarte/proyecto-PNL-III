# Corridas del sistema completo

Cada corrida de `scripts.evaluar_sistema` suma una fila. Sirve para comparar antes y después de un cambio en `configs/config.yaml`.

- **p50 y p95:** mediana y percentil 95.
- **Acierto:** en las de opciones, elegir la correcta. En las libres, que la respuesta traiga el dato clave (`clave` en el archivo de preguntas).
- **Tutor solo:** el borrador de la primera vuelta, antes del verificador. Muestra cuántas habría acertado el sistema sin verificador.
- **Semantic similarity:** coseno entre los embeddings de la respuesta y de la esperada, con el modelo de la búsqueda.
- **Costo:** con los precios de `configs/config.yaml`, sin el descuento de OpenAI por caché. El costo real puede ser algo menor.

| Corrida | Preguntas de | Candidatos | Fragmentos | Preguntas | Aciertos | Aciertos con opciones | Aciertos libres (dato clave) | Aciertos del tutor solo | Cita la página esperada | Sin respaldo | Con 2 vueltas | La 2.ª vuelta arregló / arruinó | Semantic similarity (promedio) | Segundos p50 | Segundos p95 | Tutor p50 (s) | Verificador p50 (s) | Tokens de entrada (promedio) | Tokens de salida (promedio) | Costo por pregunta (promedio, US$) | Costo total (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | test | 20 | 5 | 30 | 27 de 27 | 5 de 5 | 22 de 22 | 27 de 27 | 23 de 28 | 0 | 5 | 0 / 0 | 0.9 | 9.9 | 17.1 | 7.8 | 2.5 | 9149 | 536 | 0.00118 | 0.0355 |
| test_2 | test | 20 | 5 | 30 | 26 de 27 | 5 de 5 | 21 de 22 | 26 de 27 | 25 de 28 | 0 | 4 | 0 / 0 | 0.9 | 8.3 | 18.2 | 6.1 | 2.5 | 8961 | 507 | 0.00115 | 0.0345 |
| test_3 | test | 20 | 5 | 30 | 25 de 27 | 5 de 5 | 20 de 22 | 24 de 27 | 25 de 28 | 0 | 4 | 1 / 0 | 0.9 | 8.6 | 17.8 | 5.5 | 2.4 | 8797 | 478 | 0.00112 | 0.0336 |
