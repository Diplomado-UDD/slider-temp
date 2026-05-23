## 1. Backend — server.py

- [x] 1.1 Añadir expansiones de Queen en la constante `TOKEN_COMPLETIONS` (Freddie Mercury, Brian May, Roger Taylor, John Deacon).

## 2. Frontend — index.html

- [x] 2.1 Añadir contenedor HTML de pestañas (Tabs) y estilos CSS "Nothing Style" en `index.html`.
- [x] 2.2 Modificar el JavaScript para alternar entre el Prompt 1 y el Prompt 2 de forma reactiva al hacer clic en las pestañas.
- [x] 2.3 Resetear el estado del token ganador y las barras de probabilidad al alternar pestañas, y gatillar un nuevo fetch del prompt activo.

## 3. Verificación

- [x] 3.1 Escribir pruebas en `test_server.py` para asegurar que el prompt de Queen devuelva `"Freddie Mercury"` (o `"Freddie"`) con alta probabilidad a T=0.1.
- [x] 3.2 Verificar que el slider altere en tiempo real la probabilidad de `"Freddie Mercury"` en el frontend de forma fluida.
