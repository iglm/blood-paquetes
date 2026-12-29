# Sílabas de haiku (`lit19_haiku_silabas`)

## Propósito

Comprueba si tres versos siguen el patrón silábico clásico del haiku, 5-7-5, calcula el total de sílabas y mide cuánto se desvía un trío de versos de ese patrón sumando las diferencias absolutas verso a verso.

## Funciones

- `es_haiku(verso1: u64, verso2: u64, verso3: u64) -> bool`: Devuelve `true` solo cuando las sílabas son exactamente 5, 7 y 5.
- `total_silabas(verso1: u64, verso2: u64, verso3: u64) -> u64`: Suma de las sílabas de los tres versos; en un haiku exacto vale 17.
- `desviacion_total(verso1: u64, verso2: u64, verso3: u64) -> u64`: Suma de las diferencias absolutas respecto del patrón 5-7-5; 0 en un haiku exacto.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit19_haiku_silabas.es_haiku(5, 7, 5)  // true
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de suma y comparación de conteos asociadas a `statistics` y de aritmética entera exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python ni de terceros. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario/editorial normal (conteos de sílabas por verso); sumas pensadas para ese dominio, no para valores cercanos a 2^64-1.
