# Guía completa

Cómo instalar, comprobar, usar y volver a medir el proyecto, con tiempos, costos y problemas conocidos. Los tiempos son de una instalación desde cero en Windows 11.

## Sistemas

- Windows 10 u 11, Linux (x86_64 o ARM) o Mac con Apple Silicon y macOS 14 o más nuevo.
- En Mac con procesador Intel no se puede instalar: la versión de PyTorch del proyecto no tiene paquete para ese procesador.
- Disco: unos 2,5 GB en Windows y Mac. En Linux, más, porque PyTorch trae CUDA.

## 1. Instalar (unos 5 minutos la primera vez)

```bash
git clone https://github.com/antonellagambarte/proyecto-PNL-III.git
cd proyecto-PNL-III
uv sync                             # ~1 min, baja Python 3.12 si hace falta y los paquetes
cp .env.example .env                # en cmd de Windows: copy. Completar OPENAI_API_KEY
uv run python -m scripts.ingestar   # ~2 min, baja intfloat/multilingual-e5-small (~470 MB)
```

## 2. Comprobar

```bash
uv run pytest                                 # tests unitarios, ~1 min, sin LLM ni costo
uv run --no-project scripts/verificar_llm.py  # una llamada chica a OpenAI
```

## 3. Usar

En dos terminales:

```bash
uv run uvicorn app.main:app                      # la primera vez ~2 min: baja el re-ranker (~470 MB)
uv run python -m streamlit run app/pantalla.py   # abre http://localhost:8501
```

- La API está lista cuando muestra `Application startup complete`.
- La primera vez, Streamlit pide un email en la terminal. Con Enter se saltea.
- Se apagan con Ctrl+C.

Para probar la API sin la pantalla:

- Linux y Mac: el `curl` del README.
- Windows: http://127.0.0.1:8000/docs, en `POST /consultas` → *Try it out*. El `curl` del README no anda en Windows: en PowerShell `curl` es otro comando, y en cmd y Git Bash las tildes llegan mal.

## 4. Volver a medir

Los comandos escriben en `reports/` y pisan los archivos que ya están. Con un `<nombre>` nuevo no se tocan las corridas guardadas, pero `corridas.md` suma una fila.

| Paso | Comando | Usa el LLM | Tiempo y costo aproximados |
|---|---|---|---|
| 1 | `uv run python -m scripts.evaluar_busqueda [practica\|test\|robustez]` | No | ~1 min cada conjunto |
| 2 | `uv run python -m scripts.evaluar_sistema <nombre> [practica\|test\|robustez]` | Sí | ~5 min y ~US$ 0,03 cada 30 preguntas |
| 3 | `uv run --with deepeval==4.3.6 python -m scripts.juzgar_respuestas <nombre> [practica\|test]` | Sí, con gpt-5.4 | ~US$ 1,2 cada 30 preguntas |
| 4 | `uv run python -m scripts.comparar_robustez` (después de los pasos 1 y 2 con `robustez`) | No | segundos |
| 5 | `uv run python -m scripts.probar_ataques` | Sí | unos centavos |
| 6 | `uv run --with matplotlib==3.11.2 python -m scripts.graficos` | No | segundos |
| 7 | `uv run python -m scripts.resumen` | No | segundos |

El paso 7 arma `reports/README.md`, que junta las mediciones de la búsqueda, del sistema completo y del juez.

## 5. Problemas conocidos

- **Windows, `FileNotFoundError` dentro de `transformers` después de `uv sync`:** la carpeta del proyecto tiene una ruta muy larga (Windows corta en 260 caracteres). Clonar en una ruta corta, por ejemplo `C:\proyectos\`, o activar las rutas largas de Windows.
- **Windows, `Acceso denegado (os error 5)` la primera vez que se corre un comando:** el antivirus está revisando el programa nuevo. Repetir el comando.
- **Avisos de Hugging Face sobre *symlinks* o `HF_TOKEN`:** no afectan.
- **La primera vez parece colgado:** la ingesta y la API bajan un modelo de ~470 MB cada una.
