## ADDED Requirements

### Requirement: Fetch automático al soltar el slider
La interfaz SHALL disparar una consulta a `/api/logprobs` automáticamente cuando el usuario suelta el slider de temperatura, sin requerir un botón adicional. Se aplicará un debounce de 400 ms para evitar llamadas excesivas.

#### Scenario: Usuario suelta el slider
- **WHEN** el usuario libera el slider tras moverlo
- **THEN** el sistema espera 400 ms y dispara el fetch con el valor actual de temperatura

#### Scenario: Carga inicial de página
- **WHEN** la página termina de cargar
- **THEN** el sistema dispara automáticamente un fetch con temperatura = 1.0

#### Scenario: Fetch en progreso
- **WHEN** hay un fetch en curso
- **THEN** el sistema muestra un spinner visible y no bloquea el slider

#### Scenario: Error de API
- **WHEN** el fetch retorna error
- **THEN** el sistema muestra el mensaje de error y el spinner desaparece
