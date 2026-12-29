# Índice de legibilidad (`len05_indice_legibilidad`)

## Propósito

Estima la facilidad de lectura de un texto con una fórmula simplificada propia de este paquete, creada para esta colección: no se atribuye a ningún autor ni reproduce ninguna fórmula publicada de legibilidad. El índice va de 0 a 100 en el uso normal, y un valor mayor indica un texto más fácil de leer.

La fórmula propia es: penalización = palabras por oración (división entera) + sílabas por palabra multiplicadas por 10 (división entera); índice = 100 − penalización, con saturación en 0 si la penalización llega a 100 o más. Así, las oraciones largas y las palabras con muchas sílabas reducen el índice. Si el número de oraciones o el de palabras es cero, la penalización y el índice devueltos son 0, para evitar una división por cero.

## Funciones

- `penalizacion_total(palabras: u64, oraciones: u64, silabas: u64) -> u64`: Suma de `palabras / oraciones` y `silabas * 10 / palabras`, con división entera truncada. Devuelve 0 si `oraciones` o `palabras` es 0.
- `indice_legibilidad(palabras: u64, oraciones: u64, silabas: u64) -> u64`: `100` menos la penalización total, saturado en 0. Devuelve 0 si `oraciones` o `palabras` es 0.
- `es_legible(indice: u64, umbral: u64) -> bool`: Devuelve `true` cuando `indice >= umbral`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len05_indice_legibilidad.indice_legibilidad(200, 10, 300)  // 65
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio de `statistics` y de aritmética racional exacta de `fractions`, combinadas en la fórmula simplificada propia declarada arriba. Es código original escrito para este paquete: no se copió código de Python ni fórmula de ningún autor. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso editorial normal (conteos de palabras, oraciones y sílabas de textos reales); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1. La resta del índice está saturada en 0, así que no hay desbordamiento por debajo de cero en ningún dominio.
