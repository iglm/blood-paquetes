# Luminancia simple de un color (`art14_luminancia_simple`)

## Propósito

Calcula la luminancia aproximada de un color RGB con los pesos enteros clásicos 299, 587 y 114 sobre 1000, decide si el color es claro, expresa la luminancia en porcentaje y mide la diferencia de luminancia entre dos colores. Un canal fuera de 0 a 255 devuelve luminancia 0, como el negro: es el convenio declarado de este paquete.

## Funciones

- `luminancia(r: u64, g: u64, b: u64) -> u64`: Luminancia `(299*r + 587*g + 114*b) / 1000`, de 0 a 255; 0 si algún canal supera 255.
- `es_claro(r: u64, g: u64, b: u64) -> bool`: Verdadero si la luminancia es 128 o más.
- `luminancia_porcentaje(r: u64, g: u64, b: u64) -> u64`: Luminancia expresada de 0 a 100 por ciento.
- `diferencia_luminancia(r: u64, g: u64, b: u64, r2: u64, g2: u64, b2: u64) -> u64`: Diferencia absoluta de luminancia entre dos colores, sin signo.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art14_luminancia_simple.luminancia(255, 255, 255)  // 255
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de color y brillo del módulo `colorsys`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Canales de 0 a 255; fuera de ese dominio la luminancia es 0, y ese centinela lo heredan `es_claro`, `luminancia_porcentaje` y `diferencia_luminancia`. La suma ponderada máxima es 255000 y no desborda.
