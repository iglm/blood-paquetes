# Oraciones por párrafo (`len02_oraciones_por_parrafo`)

## Propósito

Mide la extensión media de los párrafos de un texto: cuántas oraciones hay por párrafo, expresado multiplicado por 100 para conservar dos decimales con aritmética entera (400 significa 4,00 oraciones por párrafo). También estima el total de oraciones a partir de un promedio dado y permite comprobar si los párrafos superan un umbral de extensión. Si el número de párrafos es cero, el promedio devuelto es 0 y la comprobación de extensión devuelve `false`, para evitar una división por cero.

## Funciones

- `promedio_x100(oraciones: u64, parrafos: u64) -> u64`: Promedio de oraciones por párrafo multiplicado por 100, con redondeo mitad arriba. Devuelve 0 si `parrafos` es 0.
- `oraciones_estimadas(parrafos: u64, promedio: u64) -> u64`: Total estimado de oraciones para `parrafos` párrafos con un promedio dado en formato x100, con redondeo mitad arriba.
- `es_parrafo_largo(oraciones: u64, parrafos: u64, umbral_x100: u64) -> bool`: Devuelve `true` cuando el promedio x100 alcanza o supera `umbral_x100`; devuelve `false` si `parrafos` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len02_oraciones_por_parrafo.promedio_x100(24, 6)  // 400
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso editorial normal (conteos de oraciones y párrafos de textos reales y promedios x100 acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
