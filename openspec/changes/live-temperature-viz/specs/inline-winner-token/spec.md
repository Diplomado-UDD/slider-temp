## ADDED Requirements

### Requirement: Token ganador incrustado en la frase
La interfaz SHALL mostrar el token de mayor probabilidad directamente dentro del texto de la frase, en el lugar del `___`, con highlight visual. El token SHALL actualizarse en cada respuesta exitosa de la API.

#### Scenario: Respuesta exitosa con token ganador
- **WHEN** el fetch retorna resultados
- **THEN** el token de mayor probabilidad (índice 0) aparece en la frase con color verde destacado y una transición fade

#### Scenario: Token ganador cambia entre consultas
- **WHEN** el token #1 de la respuesta difiere del anterior
- **THEN** el span del token hace fade-out y fade-in con el nuevo token

#### Scenario: Token contiene whitespace o caracteres especiales
- **WHEN** el token ganador inicia con espacio u otro caracter no imprimible
- **THEN** el sistema muestra la versión `.trim()` del token en la frase

#### Scenario: Estado inicial antes del primer fetch
- **WHEN** la página aún no ha recibido respuesta de la API
- **THEN** el lugar del token muestra `___` en estilo dashed
