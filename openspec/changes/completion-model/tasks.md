## 1. Backend — server.py

- [x] 1.1 Cambiar `client.chat.completions.create` por `client.completions.create` con `model="gpt-3.5-turbo-instruct"`
- [x] 1.2 Reemplazar el argumento `messages=[...]` por `prompt=req.prompt`
- [x] 1.3 Cambiar `logprobs=True, top_logprobs=req.top_k` por `logprobs=min(req.top_k, 5)`
- [x] 1.4 Adaptar el parsing: leer `choice.logprobs.top_logprobs[0]` (dict) en lugar de `choice.logprobs.content[0].top_logprobs`

## 2. Verificación

- [x] 2.1 Probar con T=0.1 → verificar que el token #1 es ` temprano` (o similar, continuación real del refrán)
- [x] 2.2 Probar con T=2.0 → verificar que la distribución se aplana notablemente
- [x] 2.3 Verificar que `top_k=10` en el request no causa error (silenciado a 5)
