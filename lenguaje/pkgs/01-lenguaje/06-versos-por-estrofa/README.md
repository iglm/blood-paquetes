# Versos por estrofa (`len06_versos_por_estrofa`)

## Propósito

Resume la estructura de un poema a partir del total de versos y del número de estrofas: el promedio de versos por estrofa con redondeo mitad arriba, los versos que sobran al repartir en partes iguales y si el reparto es exacto (poema regular). Si el número de estrofas es cero, el promedio y el resto devueltos son 0 y el poema no se considera regular, para evitar una división por cero.

## Funciones

- `promedio(total_versos: u64, estrofas: u64) -> u64`: Versos por estrofa, calculado como `total_versos / estrofas` con redondeo mitad arriba (4.5 sube a 5). Devuelve 0 si `estrofas` es 0.
- `resto(total_versos: u64, estrofas: u64) -> u64`: Versos que quedan fuera de un reparto igualitario, `total_versos % estrofas`. Devuelve 0 si `estrofas` es 0.
- `es_regular(total_versos: u64, estrofas: u64) -> bool`: Devuelve `true` cuando hay versos y estrofas y el total se reparte sin resto entre las estrofas.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len06_versos_por_estrofa.promedio(28, 7)  // 4
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario normal (conteos de versos y estrofas de un poema o de una antología); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
