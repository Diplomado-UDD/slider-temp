## MODIFIED Requirements

### Requirement: El servidor usa completion puro para predecir el siguiente token
El servidor SHALL usar el endpoint `/v1/completions` con `model="gpt-3.5-turbo-instruct"` para predecir el token siguiente al prompt, de modo que el resultado refleje la distribución real sobre el texto y no sobre una respuesta asistente.

#### Scenario: Prompt de texto abierto
- **WHEN** el servidor recibe `prompt="No por mucho madrugar amanece más"` con temperatura baja
- **THEN** el token #1 SHALL ser una continuación del texto (ej. `" temprano"`) con probabilidad dominante

#### Scenario: top_k excede el límite del endpoint
- **WHEN** el cliente envía `top_k > 5`
- **THEN** el servidor SHALL silenciar a `min(top_k, 5)` sin error
