# Duración de una canción (`mus06_duracion_cancion`)

## Propósito

Calcula cuánto dura una canción a partir de su número de compases, los pulsos por compás y el tempo en pulsos por minuto (bpm): la duración en segundos es compases por pulsos por 60 dividido entre bpm, con división entera que trunca. También da la duración en milisegundos y descompone un total de segundos en minutos y segundos restantes.

## Funciones

- `duracion_segundos(compases: u64, pulsos_por_compas: u64, bpm: u64) -> u64`: Duración truncada a segundos enteros; devuelve 0 fuera del dominio seguro.
- `duracion_milisegundos(compases: u64, pulsos_por_compas: u64, bpm: u64) -> u64`: Duración truncada a milisegundos enteros; devuelve 0 fuera del dominio seguro.
- `minutos_parte(segundos: u64) -> u64`: Minutos completos contenidos en `segundos`.
- `segundos_parte(segundos: u64) -> u64`: Segundos que quedan tras quitar los minutos completos, entre 0 y 59.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus06_duracion_cancion.duracion_segundos(32, 4, 120)  // 64
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética de enteros y de duraciones del módulo `datetime`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Dominio seguro de `duracion_segundos` y `duracion_milisegundos`: compases entre 0 y 1000000, pulsos por compás entre 1 y 64 y bpm entre 1 y 1000; fuera de ese dominio devuelven 0, lo que evita la división por cero y acota el producto intermedio mayor a 1000000 * 64 * 60000, muy por debajo de 2^64-1. `minutos_parte` y `segundos_parte` aceptan cualquier `u64`, porque solo dividen o toman resto entre 60.
