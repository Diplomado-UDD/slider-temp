## Context

Actualmente el frontend de `index.html` tiene un prompt estático. El backend en `server.py` ya soporta dinámicamente cualquier prompt, pero requiere expandir los mapeos de completado de BPE para dar soporte a la frase sobre el cantante de Queen.

## Goals / Non-Goals

**Goals:**
- Crear una interfaz de pestañas (Tabs) en el frontend para cambiar entre el Prompt 1 ("No por mucho madrugar...") y el Prompt 2 ("El cantante de Queen se llama...").
- Mantener la arquitectura de cálculo de Softmax 100% en tiempo real del lado del cliente.
- Agregar soporte en `server.py` para mapear de forma limpia los tokens de Queen (ej: `" Fred"` -> `"Freddie Mercury"`).

**Non-Goals:**
- Permitir prompts libres definidos por el usuario (esta demo didáctica se enfoca en dos casos de uso predefinidos altamente contrastantes: refranes vs. conocimiento).

## Decisions

### D1: Diseño de Pestañas minimalistas ("Nothing Style")
- Usaremos botones planos con bordes sutiles y transiciones de opacidad para el estado activo. Se sitúan directamente sobre el contenedor del prompt.
- Razón: Alineado con la estética premium y minimalista ("Nothing Style").

### D2: Expansiones de Tokens adicionales en el Servidor
- Añadiremos mapeos específicos para Queen en la constante `TOKEN_COMPLETIONS` en `server.py`:
  - `" Fred"`, `" Freddie"`, `" Freddie"` -> `"Freddie Mercury"`
  - `" Brian"` -> `"Brian May"`
  - `" Roger"` -> `"Roger Taylor"`
  - `" John"` -> `"John Deacon"`

## Risks / Trade-offs

- **[Riesgo]** Mapeos estáticos incompletos en el backend → **[Mitigación]** El backend usa la extracción dinámica por regex (`extract_completed_word`) con `max_tokens=10` para el token ganador. El mapeo estático es solo un fallback de limpieza para las alternativas secundarias.
