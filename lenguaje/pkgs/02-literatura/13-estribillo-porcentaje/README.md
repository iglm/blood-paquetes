# Porcentaje de estribillo (`lit13_estribillo_porcentaje`)

## Propósito

Mide qué parte de un poema o canción ocupa el estribillo: porcentaje entero de versos de estribillo sobre el total con redondeo mitad arriba, versos restantes fuera del estribillo y comprobación de si el porcentaje alcanza un umbral. Si el total de versos es cero, el porcentaje devuelto es 0 para evitar una división por cero.

## Funciones

- `porcentaje_estribillo(versos_estribillo: u64, versos_totales: u64) -> u64`: Porcentaje entero de versos de estribillo, calculado como `versos_estribillo * 100 / versos_totales` con redondeo mitad arriba. Devuelve 0 si `versos_totales` es 0.
- `versos_sin_estribillo(versos_totales: u64, versos_estribillo: u64) -> u64`: Versos que no pertenecen al estribillo; devuelve 0 si el estribillo supera al total, para no restar por debajo de cero.
- `supera_umbral(versos_estribillo: u64, versos_totales: u64, umbral: u64) -> bool`: Devuelve `true` cuando el porcentaje de estribillo es mayor o igual que `umbral`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit13_estribillo_porcentaje.porcentaje_estribillo(12, 48)  // 25
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Versos de estribillo y versos totales de una canción o poema real, con estribillo menor o igual que el total para que el porcentaje quede entre 0 y 100; total cero devuelve 0 y `supera_umbral` devuelve `false`.
