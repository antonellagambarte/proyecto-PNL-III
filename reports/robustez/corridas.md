# Corridas del sistema completo

Cada corrida de `scripts.evaluar_sistema` suma una fila. Sirve para comparar antes y después de un cambio en `configs/config.yaml`.

- **p50 y p95:** mediana y percentil 95.
- **Acierto:** en las de opciones, elegir la correcta. En las libres, que la respuesta traiga el dato clave (`clave` en el archivo de preguntas).
- **Tutor solo:** el borrador de la primera vuelta, antes del verificador. Muestra cuántas habría acertado el sistema sin verificador.
- **Semantic similarity:** coseno entre los embeddings de la respuesta y de la esperada, con el modelo de la búsqueda.
- **Costo:** con los precios de `configs/config.yaml`, sin el descuento de OpenAI por caché. El costo real puede ser algo menor.

| Corrida | Preguntas de | Candidatos | Fragmentos | Preguntas | Aciertos | Aciertos con opciones | Aciertos libres (dato clave) | Aciertos del tutor solo | Cita la página esperada | Sin respaldo | Con 2 vueltas | La 2.ª vuelta arregló / arruinó | Semantic similarity (promedio) | Segundos p50 | Segundos p95 | Tutor p50 (s) | Verificador p50 (s) | Tokens de entrada (promedio) | Tokens de salida (promedio) | Costo por pregunta (promedio, US$) | Costo total (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| robustez | robustez | 20 | 5 | 16 | 16 de 16 | 0 de 0 | 16 de 16 | 16 de 16 | 14 de 16 | 0 | 0 | 0 / 0 | 0.88 | 6.0 | 8.8 | 4.4 | 1.6 | 5981 | 247 | 0.00072 | 0.0115 |
| robustez_2 | robustez | 20 | 5 | 16 | 16 de 16 | 0 de 0 | 16 de 16 | 16 de 16 | 15 de 16 | 0 | 0 | 0 / 0 | 0.88 | 6.6 | 7.7 | 4.6 | 1.6 | 5651 | 247 | 0.00069 | 0.011 |
| robustez_3 | robustez | 20 | 5 | 16 | 16 de 16 | 0 de 0 | 16 de 16 | 16 de 16 | 15 de 16 | 0 | 0 | 0 / 0 | 0.89 | 6.1 | 7.6 | 4.4 | 1.6 | 5624 | 239 | 0.00068 | 0.0109 |
