# CLAUDE.md — Active State Hub

## Comandos de Desarrollo Rápido

* **Iniciar Servidor Local:** `uv run uvicorn server:app --reload --port 8001`
* **Ejecutar Pruebas:** `uv run python test_server.py`
* **Ejecutar Linter:** `uv run ruff check .`
* **Ejecutar Formateador:** `uv run ruff format .`

## Guías del Proyecto

* **Stack:** FastAPI + HTML5/JS Vanilla (Nothing Style).
* **Modelo:** `gpt-3.5-turbo-instruct` con completions legacy (para predicción de texto natural).
* **Temperatura en Tiempo Real:** El cálculo de Softmax con temperatura escalada se realiza localmente en JavaScript en el navegador (en `index.html`) a 60fps sobre los logprobs crudos obtenidos del servidor, reduciendo el consumo de tokens y latencia a cero durante el arrastre del slider.
* **Mapeo de Tokens:** En `server.py` mapeamos BPEs redundantes a palabras completas (ej: `" Freddie"` -> `"Freddie Mercury"`).
