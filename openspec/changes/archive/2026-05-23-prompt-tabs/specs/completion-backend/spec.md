## MODIFIED Requirements

### Requirement: El servidor usa completion puro para predecir el siguiente token
El servidor SHALL usar el endpoint `/v1/completions` con `model="gpt-3.5-turbo-instruct"` para predecir el token siguiente a cualquier prompt dinámico enviado por el cliente, completándolo de forma limpia a palabras legibles y realizando mapeos predefinidos de tokens a palabras completas.

#### Scenario: Prompt de texto abierto
- **WHEN** el servidor recibe `prompt="No por mucho madrugar amanece más"` o `prompt="El cantante de Queen se llama"` con temperatura baja
- **THEN** el token #1 SHALL ser una continuación limpia del texto (ej. `"temprano"` o `"Freddie"`) con probabilidad dominante, expandiendo fragmentos BPE a palabras completas si es necesario.

#### Scenario: top_k excede el límite del endpoint
- **WHEN** el cliente envía `top_k > 5`
- **THEN** el servidor SHALL silenciar a `min(top_k, 5)` sin error
