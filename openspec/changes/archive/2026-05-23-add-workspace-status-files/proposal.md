## Why

Durante la auditoría de control de calidad (QA), se identificó la ausencia de archivos clave de gestión de estado del workspace (`CLAUDE.md` como Active State Hub y `.agent_memory.log` para registro de heurísticas aprendidas). Añadir estos archivos robustece la consistencia del repositorio y simplifica el onboarding y mantenimiento por futuros agentes/desarrolladores.

## What Changes

- **Active State Hub (`CLAUDE.md`)**: Creación de un archivo en la raíz del repositorio que resume el estado activo, comandos de verificación rápidos y convenciones del proyecto.
- **Aprendizaje Heurístico (`.agent_memory.log`)**: Registro estructurado de directrices de compilación de hardware ARM y lecciones sobre el comportamiento de logprobs legacy de OpenAI.

## Capabilities

### New Capabilities
- `workspace-governance`: Incorporación de esquemas de autogestión de estado activo y directrices de auditoría para mejorar la robustez de las sesiones de pair-programming.

### Modified Capabilities
<!-- None -->

## Impact

- `CLAUDE.md`: Nuevo archivo de texto informativo en la raíz.
- `.agent_memory.log`: Nuevo archivo de registro en la raíz.
