# Guía completa

Cómo instalar, comprobar, usar y volver a medir el proyecto, con tiempos, costos y problemas conocidos. Los tiempos son de una instalación desde cero en Windows 11.

## Sistemas

- Windows 10 u 11, Linux (x86_64 o ARM) o Mac con Apple Silicon y macOS 14 o más nuevo.
- En Mac con procesador Intel no se puede instalar: la versión de PyTorch del proyecto no tiene paquete para ese procesador.
- Disco: unos 2,5 GB en Windows y Mac. En Linux, más, porque PyTorch trae CUDA.

## 1. Instalar

```bash
git clone https://github.com/antonellagambarte/proyecto-PNL-III.git
cd proyecto-PNL-III
uv sync                             
cp .env.example .env                # en cmd de Windows: copy. Completar OPENAI_API_KEY
uv run python -m scripts.ingestar   # baja intfloat/multilingual-e5-small (~470 MB)
```

## 2. Comprobar

```bash
uv run pytest                                 # tests unitarios
uv run --no-project scripts/verificar_llm.py  # una llamada chica a OpenAI
```

## 3. Usar

En dos terminales:

```bash
uv run uvicorn app.main:app                      
uv run python -m streamlit run app/pantalla.py   # abre http://localhost:8501
```

- La API está lista cuando muestra `Application startup complete`.
- La primera vez, Streamlit pide un email en la terminal. Con Enter se saltea.
- Se apagan con Ctrl+C.

Para probar la API sin la pantalla: http://127.0.0.1:8000/docs

## 4. Mediciones

Los comandos escriben en `reports/` y pisan los archivos que ya están. Con un `<nombre>` nuevo no se tocan las corridas guardadas, pero `corridas.md` suma una fila.

| Paso | Qué hace | Comando | Usa el LLM |
|---|---|---|---|
| 1 | Mide la búsqueda sola: Recall, Precision, MRR, nDCG, context recall y tiempos de las cuatro variantes | `uv run python -m scripts.evaluar_busqueda [practica\|test\|robustez]` | No |
| 2 | Corre el sistema completo con todas las preguntas y mide aciertos, citas, tiempos, tokens y costo | `uv run python -m scripts.evaluar_sistema <nombre> [practica\|test\|robustez]` | Sí |
| 3 | Juzga las respuestas de una corrida con DeepEval: Answer Relevancy y Faithfulness | `uv run --with deepeval==4.3.6 python -m scripts.juzgar_respuestas <nombre> [practica\|test]` | Sí, con gpt-5.4 |
| 4 | Compara cada pregunta original de robustez con su versión cambiada (después de los pasos 1 y 2 con `robustez`) | `uv run python -m scripts.comparar_robustez` | No |
| 5 | Corre las preguntas de ataque y fuera de tema, y comprueba que el sistema las frene | `uv run python -m scripts.probar_ataques` | Sí |
| 6 | Junta todas las mediciones en `reports/README.md` | `uv run python -m scripts.resumen` | No |
