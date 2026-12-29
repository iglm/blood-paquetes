# Proporción de verbos (`lit16_verbos_proporcion`)

## Propósito

Calcula qué porcentaje de las palabras de un texto son verbos, con redondeo mitad arriba, y permite comprobar si esa proporción alcanza un umbral dado. Si el total de palabras es cero, el porcentaje devuelto es 0 y la comparación con el umbral devuelve `false`, para evitar una división por cero.

## Funciones

- `porcentaje_verbos(verbos: u64, total_palabras: u64) -> u64`: Porcentaje entero de verbos sobre el total de palabras, calculado como `verbos * 100 / total_palabras` con redondeo mitad arriba (12.5 sube a 13). Devuelve 0 si `total_palabras` es 0.
- `supera_umbral(verbos: u64, total_palabras: u64, umbral: u64) -> bool`: Devuelve `true` cuando el porcentaje de verbos es mayor o igual que `umbral`; devuelve `false` si el total es 0.
- `proporcion_valida(verbos: u64, total_palabras: u64) -> bool`: Devuelve `true` cuando el total es mayor que 0 y los verbos no superan el total de palabras.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit16_verbos_proporcion.porcentaje_verbos(45, 60)  // 75
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y proporción de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python ni de terceros. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario/editorial normal (conteos de palabras y verbos de un texto, porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
