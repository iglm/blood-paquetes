# Octava de una nota MIDI (`mus03_octava_nota_midi`)

## Propósito

Calcula la octava de una nota MIDI en la convención científica en la que el do central es la nota 60 y pertenece a la octava 4: la octava es la nota dividida entre 12 menos 1. Las notas 0 a 11 pertenecen a la octava -1, que no se puede representar en `u64`, así que devuelven el centinela 99, igual que cualquier nota mayor que 127. La octava 9 queda recortada por el límite MIDI: va de la nota 120 a la 127.

## Funciones

- `octava_midi(nota: u64) -> u64`: Octava científica de la nota (60 da 4); 99 si la nota es menor que 12 o mayor que 127.
- `es_nota_midi_valida(nota: u64) -> bool`: Verdadero si la nota está entre 0 y 127.
- `primera_nota_octava(octava: u64) -> u64`: Primera nota (el do) de la octava 0 a 9; 999 si la octava es mayor que 9.
- `ultima_nota_octava(octava: u64) -> u64`: Última nota de la octava 0 a 9, recortada a 127 en la octava 9; 999 si la octava es mayor que 9.
- `es_do(nota: u64) -> bool`: Verdadero si la nota es un do válido (múltiplo de 12 entre 0 y 127).

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus03_octava_nota_midi.octava_midi(60)  // 4
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Notas MIDI de 0 a 127 y octavas de 0 a 9. La resta de la octava solo se hace con notas de 12 en adelante, así que no hay underflow; las multiplicaciones de rango solo se hacen con octavas de 9 o menos y el producto mayor es 120, sin desbordamiento con ninguna entrada `u64`. Los centinelas 99 y 999 quedan fuera de todo resultado real.
