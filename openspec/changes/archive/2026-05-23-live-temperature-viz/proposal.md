## Why

La demo actual requiere que el profesor haga click en un botón tras mover el slider, interrumpiendo la narrativa. Para una clase online donde se comparte pantalla, el efecto de la temperatura debe ser visible **en tiempo real** mientras el profesor narra — sin fricción de interacción.

Además, el token ganador no aparece en la frase, perdiendo el "momento wow" pedagógico: que la frase cambia de significado cuando la temperatura es alta.

## What Changes

- El slider dispara el fetch automáticamente al soltarse (debounce 400 ms) — el botón desaparece
- El token de mayor probabilidad se muestra incrustado en la frase (`"amanece más [temprano]"`) con color destacado
- El token ganador cambia visualmente cuando el top-1 cambia al mover el slider
- Spinner visible durante el fetch para que el profesor no pierda el estado
- Fetch inicial automático al cargar la página (no esperar interacción)

## Capabilities

### New Capabilities
- `auto-fetch-on-slider`: Fetch automático al liberar el slider con debounce, eliminando el botón
- `inline-winner-token`: Token ganador incrustado en la frase con highlight visual

### Modified Capabilities
- (ninguna — cambios son puramente de UX/presentación, sin cambios de spec backend)

## Impact

- `index.html`: toda la lógica de interacción y visualización
- `server.py`: sin cambios
- Sin nuevas dependencias
