# Densidad léxica (`len04_densidad_lexica`)

## Propósito

Mide la variedad de vocabulario de un texto como la proporción de palabras únicas (formas distintas) sobre el total de palabras, expresada por mil con aritmética entera (600 significa 600 palabras únicas por cada 1000, es decir, una proporción de 0,600). En el uso normal las palabras únicas no superan el total, así que el resultado va de 0 a 1000. También estima cuántas palabras únicas cabría esperar en un total dado con una densidad conocida y permite comprobar si la densidad alcanza un umbral. Si el total es cero, la densidad devuelta es 0 y la comprobación devuelve `false`, para evitar una división por cero.

## Funciones

- `por_mil(unicas: u64, total: u64) -> u64`: Densidad léxica por mil, calculada como `unicas * 1000 / total` con redondeo mitad arriba. Devuelve 0 si `total` es 0.
- `unicas_estimadas(total: u64, densidad: u64) -> u64`: Palabras únicas estimadas para un `total` dado con una densidad por mil conocida, con redondeo mitad arriba.
- `es_densidad_alta(unicas: u64, total: u64, umbral_por_mil: u64) -> bool`: Devuelve `true` cuando la densidad por mil alcanza o supera `umbral_por_mil`; devuelve `false` si `total` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len04_densidad_lexica.por_mil(60, 100)  // 600
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de proporción y aritmética racional exacta de `fractions` y de resumen estadístico de `statistics`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso editorial normal (conteos de palabras únicas y totales de textos reales, con únicas no mayores que el total, y densidades por mil acotadas); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
