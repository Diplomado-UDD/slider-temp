## Why

El servidor usa `gpt-4o-mini` vía la API de chat (Chat Completion API, o CCA), lo que hace que el modelo prediga el inicio de una respuesta asistente ("La frase dice...") en lugar de continuar el texto del prompt. Para una demo didáctica de temperatura en LLMs, se necesita **completion puro**: el modelo predice la siguiente palabra del texto, no de una respuesta. `gpt-3.5-turbo-instruct` con el endpoint legacy `/v1/completions` produce este comportamiento.

## What Changes

- `server.py`: reemplazar `chat.completions.create` por `completions.create` con `model="gpt-3.5-turbo-instruct"`
- Adaptar el parsing de logprobs del formato chat (lista de objetos) al formato completion (lista de dicts `{token: logprob}`)
- Ajustar `top_k` máximo de 20 → 5 (límite del endpoint legacy)
- Sin cambios en `index.html` ni en el contrato de respuesta de la API

## Capabilities

### New Capabilities
- (ninguna — es una mejora interna del backend)

### Modified Capabilities
- `auto-fetch-on-slider`: sin cambios de requisito, solo el modelo subyacente cambia
- `inline-winner-token`: el token ganador ahora será una continuación real del texto (ej. " temprano") en lugar de inicio de respuesta asistente

## Impact

- `server.py`: ~15 líneas cambian (endpoint, modelo, parsing de logprobs, default top_k)
- Sin cambios en frontend
- Sin nuevas dependencias (el SDK `openai>=1.x` soporta el endpoint legacy)
- **Costo**: 10× más barato por token que gpt-4o-mini
