## Context

`server.py` actualmente usa la API de Chat Completions (CCA) con `gpt-4o-mini`. El objeto de respuesta tiene esta estructura para logprobs:

```python
choice.logprobs.content[0].top_logprobs  # lista de objetos con .token y .logprob
```

El endpoint legacy `/v1/completions` con `gpt-3.5-turbo-instruct` devuelve:

```python
choice.logprobs.top_logprobs[0]  # lista de dicts {" temprano": -0.31, ...}
```

El contrato externo (respuesta JSON de `/api/logprobs`) no cambia.

## Goals / Non-Goals

**Goals:**
- Usar `client.completions.create` con `model="gpt-3.5-turbo-instruct"`
- Adaptar el parsing de logprobs al formato dict del endpoint legacy
- Limitar `top_k` a máximo 5 (límite de la API legacy)
- Mantener el mismo schema de respuesta `TokenProb` hacia el frontend

**Non-Goals:**
- Cambiar `index.html`
- Agregar soporte multi-modelo o selección dinámica de modelo
- Modificar el contrato JSON de la API

## Decisions

### D1: Clamp top_k a 5 en el servidor, no en el cliente
- El frontend puede pedir `top_k=10` — el servidor lo silencia a `min(req.top_k, 5)`
- Alternativa descartada: validar en el `Field` de Pydantic — rompe compatibilidad si el cliente ya envía 10

### D2: Mantener `AsyncOpenAI` — el método `completions.create` es async
- El SDK `openai>=1.x` expone `client.completions.create` como corrutina
- Sin cambio de cliente ni de patrón async/await

### D3: Parsing del dict de logprobs
```python
# Completion API: top_logprobs es lista de dicts por posición de token
top_lp_dict = choice.logprobs.top_logprobs[0]  # {" temprano": -0.31, ...}
tokens = [
    TokenProb(token=tok, logprob=lp, probability=math.exp(lp))
    for tok, lp in sorted(top_lp_dict.items(), key=lambda x: x[1], reverse=True)
]
```

## Risks / Trade-offs

- **Modelo legacy** → `gpt-3.5-turbo-instruct` podría deprecarse. Mitigación: abstracción mínima, fácil de cambiar el model string
- **top_k=5** → Menos tokens visibles. Aceptado explícitamente por el usuario
- **Latencia** → Instruct suele ser más rápido que 4o-mini para 1 token. Riesgo bajo
