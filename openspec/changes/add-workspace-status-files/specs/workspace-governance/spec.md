## ADDED Requirements

### Requirement: Documentación de gobernanza del repositorio y estado activo
El repositorio SHALL contar con un archivo `CLAUDE.md` en la raíz que sirva como "Active State Hub" especificando comandos rápidos de ejecución, verificación, guías de estilo del proyecto y convenciones.

#### Scenario: Visualización del estado del proyecto
- **WHEN** un desarrollador o agente lee `CLAUDE.md`
- **THEN** SHALL encontrar una sección detallando los comandos exactos de desarrollo local, guías de código y convenciones del repositorio.

### Requirement: Registro heurístico de aprendizaje del agente
El repositorio SHALL contar con un archivo `.agent_memory.log` en la raíz que registre las heurísticas aprendidas, problemas de arquitectura/dependencias específicos del hardware M-series (ARM) y lecciones sobre la API de logprobs legacy.

#### Scenario: Consulta de heurísticas y lecciones previas
- **WHEN** un agente lee `.agent_memory.log`
- **THEN** SHALL encontrar directrices de compatibilidad de la CPU de Apple (ARM/M-series) y notas pedagógicas sobre el comportamiento de logprobs de la API de completions legacy de OpenAI.
