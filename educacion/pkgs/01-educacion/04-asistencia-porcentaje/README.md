# Asistencia en porcentaje (`edu04_asistencia_porcentaje`)

## Propósito

Convierte las sesiones asistidas sobre el total de sesiones a un porcentaje entero de asistencia, con redondeo mitad arriba, y permite comprobar si alcanza un mínimo exigido. Si el total de sesiones es cero, el porcentaje devuelto es 0 para evitar una división por cero.

## Funciones

- `asistencia_porcentaje(asistidas: u64, total: u64) -> u64`: Porcentaje entero de asistencia, calculado como `asistidas * 100 / total` con redondeo mitad arriba. Devuelve 0 si `total` es 0.
- `cumple_minimo(porcentaje: u64, minimo: u64) -> bool`: Devuelve `true` cuando `porcentaje >= minimo`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
edu04_asistencia_porcentaje.asistencia_porcentaje(18, 20)  // 90
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media ponderada de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
