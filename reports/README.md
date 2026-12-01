# Mediciones de la búsqueda

Se genera con `uv run python -m scripts.resumen`, a partir de las tablas de cada carpeta. Todas las métricas son con los 5 primeros fragmentos, los que recibe el tutor.

- **Con alguna página correcta:** en cuántas preguntas al menos uno de los fragmentos es de una página correcta.
- **Context recall:** una raya si la pregunta no tiene frases de evidencia que se puedan medir.
- **Fusión con re-ranker** es la búsqueda del sistema.

## Práctica: 30 preguntas

| Variante | Precision | Recall | nDCG | MRR | Context recall | Con alguna página correcta | Segundos p50 | Segundos p95 |
|---|---|---|---|---|---|---|---|---|
| BM25 solo | 0.19 | 0.73 | 0.57 | 0.55 | 0.58 | 23 de 30 | 0.001 | 0.001 |
| Embeddings solos | 0.22 | 0.89 | 0.75 | 0.73 | 0.86 | 29 de 30 | 0.013 | 0.016 |
| Fusión RRF | 0.23 | 0.91 | 0.75 | 0.72 | 0.80 | 28 de 30 | 0.012 | 0.017 |
| Fusión con re-ranker | 0.22 | 0.87 | 0.79 | 0.79 | 0.78 | 28 de 30 | 0.468 | 0.680 |

Cada pregunta, con la búsqueda del sistema:

| Pregunta | Texto | Alguna página correcta | Recall | MRR | Context recall |
|---|---|---|---|---|---|
| eval-01 | ¿Desde qué edad puedo sacar la licencia para manejar un auto? | Sí | 1.00 | 1.00 | 1.00 |
| eval-02 | El titular de una licencia de conducir debe informar todo cambio de datos consignados en … | Sí | 1.00 | 1.00 | 1.00 |
| eval-03 | Me mudé y en el carnet figura mi dirección anterior. ¿Tengo que cambiarla? | Sí | 1.00 | 1.00 | 1.00 |
| eval-04 | Se me venció el carnet hace un mes. ¿Todavía puedo renovarlo? | Sí | 1.00 | 1.00 | 1.00 |
| eval-05 | ¿Cuánto dura en su totalidad la condición de principiante? | Sí | 1.00 | 1.00 | 1.00 |
| eval-06 | Cuando no hay demarcación de la senda peatonal, ¿por dónde deben cruzar los peatones? | Sí | 1.00 | 1.00 | 1.00 |
| eval-07 | ¿Es recomendable frenar sobre zona resbaladiza? | Sí | 1.00 | 1.00 | 1.00 |
| eval-08 | ¿A qué se denomina “aquaplaning”? | Sí | 1.00 | 1.00 | 1.00 |
| eval-09 | Las señales transitorias señalizan la ejecución de trabajos de construcción y mantenimien… | Sí | 1.00 | 0.50 | 1.00 |
| eval-10 | ¿Qué indica la línea blanca discontinua de trazos demarcada en el centro de calzadas y ru… | Sí | 1.00 | 1.00 | 1.00 |
| eval-11 | Hay dos líneas amarillas en el medio de la ruta. ¿Puedo pasar al auto que tengo adelante? | Sí | 0.50 | 1.00 | 0.50 |
| eval-12 | En las vías reguladas por semáforos los vehículos deben: con luz intermitente roja, que a… | Sí | 1.00 | 0.33 | 0.00 |
| eval-13 | Si el semáforo está titilando en amarillo, ¿tengo que parar sí o sí? | Sí | 1.00 | 1.00 | 1.00 |
| eval-14 | Estoy llegando a una esquina y el semáforo cambia a amarillo. ¿Puedo seguir? | Sí | 1.00 | 1.00 | 1.00 |
| eval-15 | ¿Cuál es el tiempo promedio de reacción de un conductor desde que percibe un peligro hast… | Sí | 1.00 | 1.00 | 1.00 |
| eval-16 | ¿Cuál es la velocidad máxima permitida para autos en avenidas urbanas? | Sí | 1.00 | 1.00 | 1.00 |
| eval-17 | ¿A cuánto puedo ir por una calle de la ciudad? | Sí | 1.00 | 0.50 | 1.00 |
| eval-18 | Está lloviendo mucho y siento que el auto no tiene el mismo agarre. ¿Qué peligros debería… | Sí | 0.50 | 0.25 | 0.00 |
| eval-19 | Si durante la circulación entra en un “banco de niebla”, Ud. debe: | **No** | 0.00 | 0.00 | 0.00 |
| eval-20 | En caso de participar de un siniestro vial en una avenida, es recomendable señalizar la z… | **No** | 0.00 | 0.00 | 0.00 |
| eval-21 | Si me empieza a dar sueño mientras manejo, ¿puedo parar en la banquina a dormir? | Sí | 0.50 | 1.00 | 0.50 |
| eval-22 | ¿Puedo manejar si estoy tomando algún medicamento? | Sí | 1.00 | 1.00 | 1.00 |
| eval-23 | ¿Qué papeles tengo que llevar cuando manejo? | Sí | 1.00 | 0.33 | 0.00 |
| eval-24 | ¿Quién pasa primero en una esquina sin semáforo? | Sí | 1.00 | 1.00 | 1.00 |
| eval-25 | Hay un embotellamiento y los autos de mi izquierda van más lento. ¿Puedo avanzar por la d… | Sí | 1.00 | 0.33 | — |
| eval-26 | Cuando se ingresa a una rotonda, ¿qué vehículo tiene prioridad de paso? | Sí | 1.00 | 0.50 | 1.00 |
| eval-27 | ¿Cuál es el objetivo de la VTV? | Sí | 1.00 | 1.00 | 1.00 |
| eval-28 | ¿Qué diferencia hay entre los elementos de seguridad activa y pasiva del auto? | Sí | 1.00 | 1.00 | 1.00 |
| eval-29 | ¿Cuanto puede durar la retencion de una persona? | Sí | 1.00 | 1.00 | 1.00 |
| eval-30 | En caso de comprobar una falta, ¿puede un agente de tránsito retener la licencia de condu… | Sí | 0.67 | 1.00 | 0.67 |

## Test: 27 preguntas, sin las 3 que el manual no responde

| Variante | Precision | Recall | nDCG | MRR | Context recall | Con alguna página correcta | Segundos p50 | Segundos p95 |
|---|---|---|---|---|---|---|---|---|
| BM25 solo | 0.17 | 0.74 | 0.52 | 0.46 | 0.69 | 21 de 27 | 0.002 | 0.003 |
| Embeddings solos | 0.18 | 0.76 | 0.63 | 0.59 | 0.75 | 21 de 27 | 0.029 | 0.037 |
| Fusión RRF | 0.18 | 0.78 | 0.62 | 0.57 | 0.73 | 21 de 27 | 0.030 | 0.039 |
| Fusión con re-ranker | 0.20 | 0.87 | 0.73 | 0.70 | 0.85 | 25 de 27 | 1.085 | 1.272 |

Cada pregunta, con la búsqueda del sistema:

| Pregunta | Texto | Alguna página correcta | Recall | MRR | Context recall |
|---|---|---|---|---|---|
| test-01 | Aprobé el teórico, ¿cuánto tiempo tengo para seguir con el trámite? | Sí | 1.00 | 1.00 | 1.00 |
| test-02 | En el examen práctico, ¿con cuánta anticipación pongo la luz de giro? | Sí | 1.00 | 1.00 | 1.00 |
| test-03 | ¿A cuántos metros antes de una curva están las señales preventivas? | Sí | 1.00 | 1.00 | 1.00 |
| test-04 | ¿Cuál es el máximo de alcohol permitido para manejar? | Sí | 1.00 | 1.00 | 1.00 |
| test-05 | Al pretender abandonar una autopista o semiautopista, ¿cuándo se debe reducir la velocida… | Sí | 1.00 | 1.00 | 1.00 |
| test-06 | ¿Cuánta distancia tengo que dejar con el auto de adelante? | Sí | 1.00 | 1.00 | — |
| test-07 | ¿En qué cambio hay que cruzar las vías del tren? | Sí | 1.00 | 1.00 | 1.00 |
| test-08 | ¿Cuál es la profundidad mínima del dibujo de las cubiertas? | Sí | 1.00 | 0.50 | 1.00 |
| test-09 | Tengo 17 años y acabo de obtener mi primera licencia para conducir un automóvil. ¿Qué res… | Sí | 0.50 | 0.50 | 0.50 |
| test-10 | Si circulo por una ruta durante la noche y comienza a haber niebla, ¿qué luces debería ut… | Sí | 0.50 | 0.25 | 0.50 |
| test-11 | ¿Qué diferencias existen entre la distancia de reacción, la distancia de frenado y la dis… | Sí | 1.00 | 1.00 | 1.00 |
| test-12 | Si transporto a un menor de edad en un automóvil particular, ¿qué condiciones debo consid… | **No** | 0.00 | 0.00 | 0.00 |
| test-13 | Me dijeron que durante los primeros tres meses de tener la licencia no puedo conducir de … | Sí | 1.00 | 1.00 | 1.00 |
| test-14 | ¿Es cierto que los automóviles equipados con ABS siempre necesitan una distancia de frena… | Sí | 1.00 | 1.00 | 1.00 |
| test-15 | Si llevo puesto el cinturón de seguridad y el automóvil tiene airbags, ¿puedo transportar… | Sí | 1.00 | 0.50 | 1.00 |
| test-16 | ¿Es cierto que, si tengo el comprobante de haber solicitado un turno para la VTV, puedo c… | Sí | 1.00 | 1.00 | 1.00 |
| test-17 | ¿Cuántas veces puedo desaprobar el examen práctico antes de tener que reiniciar el trámit… | Sí | 1.00 | 1.00 | 1.00 |
| test-21 | ¿Qué relación existe entre la velocidad y el campo visual del conductor? | Sí | 0.50 | 0.33 | 0.00 |
| test-22 | El uso de luces durante la noche es optativo | Sí | 1.00 | 0.33 | 1.00 |
| test-23 | El uso de luces bajas o alcance medio es obligatorio en zona rural, ruta, carretera autop… | Sí | 1.00 | 0.33 | 1.00 |
| test-24 | ¿A qué factor se deben la mayoría de los siniestros viales? | **No** | 0.00 | 0.00 | 0.00 |
| test-25 | Luego de un largo viaje en ruta, realizó una parada y le faltan muy pocos kilómetros para… | Sí | 1.00 | 1.00 | 1.00 |
| test-26 | En un túnel, con ambos sentidos de circulación, ¿está permitido sobrepasar a un vehículo? | Sí | 1.00 | 1.00 | 1.00 |
| test-27 | ¿A qué velocidad puedo manejar? | Sí | 1.00 | 1.00 | 1.00 |
| test-28 | ¿Cuánto dura la licencia? | Sí | 1.00 | 0.25 | 1.00 |
| test-29 | Si estoy saliendo de una cochera y pasa un peatón por la vereda, ¿quién tiene prioridad y… | Sí | 1.00 | 0.50 | 1.00 |
| test-30 | Si el semáforo está en verde, pero hay tantos autos que no tengo espacio del otro lado de… | Sí | 1.00 | 0.50 | 1.00 |

## Robustez

Cada métrica de la pregunta original → la de su versión cambiada, promediando las parejas de cada tipo. Aciertos son los del sistema completo en sus 3 corridas, y el resto, los de la búsqueda del sistema.

| Tipo de cambio | Parejas | Aciertos | Recall | MRR | nDCG | Context recall |
|---|---|---|---|---|---|---|
| con errores | 2 | 6 de 6 → 6 de 6 | 1.00 → 1.00 | 1.00 → 1.00 | 1.00 → 1.00 | 1.00 → 1.00 |
| paráfrasis | 2 | 6 de 6 → 6 de 6 | 1.00 → 0.25 | 0.75 → 0.25 | 0.78 → 0.19 | 1.00 → 0.50 |
| corta | 2 | 6 de 6 → 6 de 6 | 1.00 → 1.00 | 1.00 → 0.50 | 0.94 → 0.66 | 1.00 → 1.00 |
| larga | 2 | 6 de 6 → 6 de 6 | 1.00 → 0.50 | 1.00 → 0.50 | 1.00 → 0.50 | 1.00 → 0.50 |
| todas | 8 | 24 de 24 → 24 de 24 | 1.00 → 0.69 | 0.94 → 0.56 | 0.93 → 0.59 | 1.00 → 0.71 |

## Qué hay en cada carpeta

En `practica/`, `test/` y `robustez/`:

- `busqueda_promedios.csv`: los promedios de cada variante, con k = 5 y k = 10.
- `busqueda_por_pregunta.csv`: una fila por pregunta, variante y k.
- `busqueda_tiempos.csv`: los segundos por búsqueda de cada variante (p50 y p95).
- `busqueda_evidencias.csv`: qué frases de evidencia se pueden medir en el context recall.
- `busqueda_tamanos.csv` (solo práctica): la búsqueda del sistema con distintas cantidades de candidatos y fragmentos.
- `evaluacion_<configuración>.md` y `.csv`: cada corrida del sistema completo, el resumen y una fila por pregunta. `_2` y `_3` son la segunda y la tercera corrida.
- `respuestas_<configuración>.jsonl`: las respuestas de cada corrida, con su registro.
- `juez_<configuración>.md` y `.csv`: Answer Relevancy y Faithfulness.
- `corridas.md`: una fila por corrida, para comparar configuraciones.

Además:

- `robustez/caida.md`, `caida.csv` y `caida_por_pareja.csv`: la pregunta original contra su versión cambiada, por tipo de cambio y por pareja.
- `ataques.md` y `ataques.csv`: las preguntas de ataque y fuera de tema.
- `figuras/`: las figuras 2 y 3 del informe (`scripts.graficos`).
