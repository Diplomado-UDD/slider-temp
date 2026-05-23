## ADDED Requirements

### Requirement: Interfaz con pestañas de selección de prompt
La interfaz de usuario SHALL tener dos pestañas (Tabs) en la parte superior del cuadro de prompt que permitan al usuario alternar entre:
1. **Refrán**: "No por mucho madrugar amanece más"
2. **Queen**: "El cantante de Queen se llama"

#### Scenario: Alternar de pestaña restablece y consulta probabilidades
- **WHEN** el usuario hace clic en la pestaña "Queen"
- **THEN** la interfaz SHALL cambiar el prompt activo a "El cantante de Queen se llama", limpiar el token ganador actual a "Freddie", y enviar una solicitud al servidor para obtener las probabilidades iniciales del nuevo prompt.

### Requirement: Animación fluida de probabilidades en tiempo real por prompt
La interfaz de usuario SHALL actualizar las barras de probabilidad y los porcentajes en tiempo real con 60fps de forma completamente local usando JavaScript cuando se desplace el slider de temperatura, manteniendo de manera independiente el estado de cada prompt.

#### Scenario: Movimiento del slider de temperatura actualiza probabilidades del prompt activo
- **WHEN** el usuario arrastra el slider de temperatura a 2.00 estando activa la pestaña "Queen"
- **THEN** la interfaz SHALL recalcular localmente la distribución Softmax sobre las probabilidades del prompt "Queen" y actualizar las barras y porcentajes de inmediato, mostrando "Freddie" con su nueva probabilidad reducida.
