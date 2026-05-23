## Context

App de una sola página (HTML + FastAPI proxy) usada en clase online para demostrar el efecto de la temperatura en modelos de lenguaje (LLMs). El profesor comparte pantalla; los alumnos observan.

Estado actual: el fetch se dispara con un botón explícito. El token ganador no aparece en la frase.

## Goals / Non-Goals

**Goals:**
- Fetch automático al soltar el slider (debounce 400 ms)
- Token #1 incrustado y destacado en la frase en todo momento
- Fetch inicial al cargar la página
- Spinner visible durante latencia de API

**Non-Goals:**
- Cambios en `server.py` o la API
- Soporte multi-frase o input de texto libre
- Comparación side-by-side de temperaturas
- Persistencia o historial

## Decisions

### D1: Debounce en `pointerup` / `touchend`, no en `input`
- `input` dispara en cada pixel → demasiadas llamadas a OpenAI
- `change` (mouseup) no dispara bien en touch → malo para iPad en clase
- **Decisión**: escuchar `pointerup` + `touchend` + `keyup` con debounce de 400 ms
- Alternativa descartada: throttle continuo — el estado intermedio no es útil

### D2: Token ganador en la frase, no solo en las barras
- La frase completa con el token visible es más pedagógica
- Usar `<span id="winner-token">` dentro del HTML de la frase
- Transición CSS `fade` al cambiar de token
- Color: verde accent2 (`#7ee787`) para el ganador

### D3: Fetch inicial automático con temperatura default (1.0)
- Sin fetch inicial, la página luce vacía al empezar la clase
- Costo: 1 llamada a API al cargar — aceptable

## Risks / Trade-offs

- **Latencia API** → Spinner claro; el slider no bloquea mientras espera
- **Rate limit OpenAI** → Si el profesor mueve muy rápido, el debounce absorbe la mayoría. No se cancela el request en vuelo (KISS)
- **Token raro como ganador** → Es el punto. Pero podría confundir si aparece en la frase. Mitigación: el token se muestra con `JSON.stringify` para escapes visibles si contiene whitespace
