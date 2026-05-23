## 1. Auto-fetch on Slider

- [x] 1.1 Eliminar el botón "Calcular probabilidades" del HTML
- [x] 1.2 Agregar listeners `pointerup` y `touchend` al slider con debounce de 400 ms
- [x] 1.3 Disparar fetch automático al cargar la página (temperatura default 1.0)
- [x] 1.4 Mostrar spinner en la zona de resultados durante el fetch (no bloquear el slider)

## 2. Inline Winner Token

- [x] 2.1 Reemplazar el `<span class="blank">___</span>` por `<span id="winner-token">___</span>` con estilos de estado inicial (dashed)
- [x] 2.2 Al recibir respuesta exitosa, actualizar `winner-token` con el token #1 (`top_tokens[0].token.trim()`)
- [x] 2.3 Aplicar clase CSS `winner` al span: color verde (`#7ee787`), sin borde dashed, con transición `fade` (opacity 0→1, 200 ms)
- [x] 2.4 Si el token ganador cambia respecto al anterior, hacer fade-out → update → fade-in

## 3. Verificación

- [x] 3.1 Probar con temperatura 0.1 → verificar que el token dominante supera >80%
- [x] 3.2 Probar con temperatura 2.0 → verificar distribución de probabilidades
- [x] 3.3 Verificar que el slider se puede mover libremente mientras hay fetch en curso
