## Why

Actualmente, el Token Probability Explorer está limitado a una sola frase fija de refrán ("No por mucho madrugar amanece más"). Para propósitos didácticos en clases sobre LLMs, es muy enriquecedor para los estudiantes comparar cómo se comportan las probabilidades de los tokens con distintas clases de frases (refranes tradicionales vs. preguntas de conocimiento general sobre cultura pop/música).

## What Changes

- **Pestañas de Selección de Prompt**: Se introduce una barra de pestañas (Tabs) en el frontend para alternar entre dos frases/prompts predefinidos:
  - **Prompt 1**: "No por mucho madrugar amanece más" (Refrán tradicional, completado: "temprano")
  - **Prompt 2**: "El cantante de Queen se llama" (Conocimiento general, completado: "Freddie")
- **Visualización y Animación**: Cada pestaña carga sus respectivas probabilidades y actualiza el texto y las barras del gráfico con animación fluida de 60fps local.
- **Soporte de Completado en Backend**: El backend de FastAPI ahora acepta dinámicamente cualquier prompt y genera su respectivo completado de forma dinámica y correcta.

## Capabilities

### New Capabilities
- `prompt-tabs-ui`: Pestañas en la interfaz que permiten alternar entre prompts y ver el comportamiento de las probabilidades y completados de manera aislada e interactiva.

### Modified Capabilities
- `completion-backend`: El backend debe recibir el prompt activo de manera dinámica y realizar el completado y mapeo de tokens (como "Freddie" -> "Freddie Mercury") adecuado para cada frase.

## Impact

- `index.html`: Modificado para incluir el control de pestañas, el mapeo de los nuevos tokens en JavaScript y la recarga de logprobs al cambiar de pestaña.
- `server.py`: Modificado para añadir las expansiones de token necesarias para la nueva frase (ej: `" Fred"` / `" Freddie"` -> `"Freddie Mercury"`).
