## Context

Se requiere incorporar en el repositorio `CLAUDE.md` y `.agent_memory.log` para estructurar la gestión de tareas, comandos del proyecto y memoria heurística a largo plazo.

## Goals / Non-Goals

**Goals:**
- Definir la estructura exacta y contenido técnico útil para `CLAUDE.md` (comandos de test, linter, local run, etc.).
- Registrar las heurísticas técnicas en `.agent_memory.log` (sobre todo compatibilidad ARM64 en macOS y logprobs/softmax legacy de OpenAI).

**Non-Goals:**
- Configurar automatizaciones de git hook en este cambio.

## Decisions

### D1: Estructura de CLAUDE.md
- Se creará con secciones breves de "Comandos Rápidos", "Directrices de Código" y "Verificaciones".
- Razón: Facilidad de consulta inmediata.

### D2: Estructura de .agent_memory.log
- Formato clave-valor en texto plano detallando las lecciones de esta sesión (API `/v1/completions`, comportamiento de logprobs y estabilidad de CPU ARM64 con Python 3.11).
- Razón: Rápido escaneo por futuros subagentes.

## Risks / Trade-offs

- Ninguno. Archivos 100% de documentación informativa y gestión de estado.
