# Pulsos por compás (`mus07_pulsos_por_compas`)

## Propósito

Interpreta la cifra de compás (numerador y denominador) de una pieza: en compases simples como 3/4 o 4/4 cada unidad del numerador es un pulso, mientras que en compases compuestos de corchea como 6/8, 9/8 o 12/8 el pulso agrupa tres corcheas y los pulsos son el numerador dividido entre 3. Un 3/8 no se trata como compuesto y un 5/8 cuenta sus cinco corcheas como pulsos.

## Funciones

- `pulsos_por_compas(numerador: u64, denominador: u64) -> u64`: Pulsos de un compás; devuelve 0 si la cifra está fuera del dominio seguro.
- `total_pulsos(compases: u64, numerador: u64, denominador: u64) -> u64`: Pulsos totales de ese número de compases; devuelve 0 si los compases superan el dominio o la cifra es inválida.
- `es_compas_compuesto(numerador: u64, denominador: u64) -> bool`: Verdadero para denominador 8 y numerador múltiplo de 3 mayor que 3 dentro del dominio (6/8, 9/8, 12/8 y también 15/8 en adelante).
- `es_compas_simple(numerador: u64, denominador: u64) -> bool`: Verdadero si la cifra es válida y no es compuesta.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus07_pulsos_por_compas.pulsos_por_compas(6, 8)  // 2
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de fracciones y aritmética de enteros de los módulos `fractions` y de la división entera con resto. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Dominio seguro: numerador entre 1 y 32 y denominador en {2, 4, 8, 16}; fuera de ese dominio `pulsos_por_compas` devuelve 0 y las funciones booleanas devuelven falso. El resto entre 3 solo se calcula cuando el denominador es 8, así que nunca hay división ni resto por cero. `total_pulsos` acepta hasta 1000000 compases, con un producto intermedio máximo de 1000000 * 32, muy por debajo de 2^64-1; por encima devuelve 0.
