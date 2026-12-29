# Duración de un reinado (`his05_duracion_reinado`)

## Propósito

Calcula la duración en años de un reinado entre su año inicial y su año final, el año central del reinado y si el reinado alcanza un umbral de duración. Por ejemplo, un reinado de 1837 a 1901 dura 64 años y su año central es 1869. Un intervalo invertido devuelve 0 en duración y en año central, y un umbral de 0 devuelve `false` en la comprobación de reinado largo.

## Funciones

- `duracion_anos(inicio: u64, fin: u64) -> u64`: Años entre `inicio` y `fin`; devuelve 0 si `fin` es anterior a `inicio`.
- `ano_mitad_reinado(inicio: u64, fin: u64) -> u64`: Año central del reinado, con la mitad truncada; devuelve 0 si `fin` es anterior a `inicio`.
- `es_reinado_largo(inicio: u64, fin: u64, umbral: u64) -> bool`: Devuelve `true` si la duración alcanza `umbral`; `false` si `umbral` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his05_duracion_reinado.duracion_anos(1837, 1901)  // 64
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de diferencia de fechas del módulo `datetime` y de aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años de reinados históricos habituales; restas y sumas pensadas para ese dominio, no para valores cercanos a 2^64-1.
