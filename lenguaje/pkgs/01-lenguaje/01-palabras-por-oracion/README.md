# Palabras por oración (`len01_palabras_por_oracion`)

## Propósito

Mide la longitud media de las oraciones de un texto: cuántas palabras hay por oración, expresado multiplicado por 100 para conservar dos decimales con aritmética entera (2000 significa 20,00 palabras por oración). También estima el total de palabras a partir de un promedio dado y permite comprobar si las oraciones superan un umbral de longitud. Si el número de oraciones es cero, el promedio devuelto es 0 y la comprobación de longitud devuelve `false`, para evitar una división por cero.

## Funciones

- `promedio_x100(palabras: u64, oraciones: u64) -> u64`: Promedio de palabras por oración multiplicado por 100, con redondeo mitad arriba. Devuelve 0 si `oraciones` es 0.
- `palabras_estimadas(oraciones: u64, promedio: u64) -> u64`: Total estimado de palabras para `oraciones` oraciones con un promedio dado en formato x100, con redondeo mitad arriba.
- `es_oracion_larga(palabras: u64, oraciones: u64, umbral_x100: u64) -> bool`: Devuelve `true` cuando el promedio x100 alcanza o supera `umbral_x100`; devuelve `false` si `oraciones` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len01_palabras_por_oracion.promedio_x100(120, 6)  // 2000
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso editorial normal (conteos de palabras y oraciones de textos reales y promedios x100 acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
