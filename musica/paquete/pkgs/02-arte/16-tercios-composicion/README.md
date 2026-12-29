# Tercios de composición (`art16_tercios_composicion`)

## Propósito

Calcula las líneas de la regla de los tercios sobre un ancho o alto dado, en qué tercio cae una posición y si un punto coincide con una intersección fuerte. La segunda línea se calcula por partes para no desbordar con totales grandes. Una posición fuera de rango, o un total cero, devuelve 3 en `celda_tercio`.

## Funciones

- `primera_linea(total: u64) -> u64`: Posición de la primera línea, `total / 3`.
- `segunda_linea(total: u64) -> u64`: Posición de la segunda línea, dos tercios de `total`, sin desbordar.
- `celda_tercio(posicion: u64, total: u64) -> u64`: Tercio 0, 1 o 2 de `posicion`; 3 si está fuera de rango o `total` es 0.
- `es_punto_fuerte(x: u64, y: u64, ancho: u64, alto: u64) -> bool`: Verdadero si `(x, y)` está en una intersección de tercios.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art16_tercios_composicion.primera_linea(900)  // 300
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Cualquier total u64: la segunda línea evita multiplicar el total por 2, así que no desborda ni cerca de 2^64-1. Degenerados: con total 1 o 2 las líneas caen en 0 y la esquina puede contar como punto fuerte; `celda_tercio` con total 0 devuelve 3.
