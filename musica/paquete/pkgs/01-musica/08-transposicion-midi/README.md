# Transposición de notas MIDI (`mus08_transposicion_midi`)

## Propósito

Transpone notas MIDI, numeradas de 0 a 127 (el do central es 60), hacia arriba o hacia abajo en semitonos, y obtiene la clase de altura de una nota, es decir su posición dentro de la octava entre 0 y 11. Cuando el resultado saldría del rango MIDI o la entrada no es una nota válida, las funciones devuelven el centinela 128, que nunca es una nota válida.

## Funciones

- `es_nota_valida(nota: u64) -> bool`: Verdadero si `nota` está entre 0 y 127.
- `transponer_arriba(nota: u64, semitonos: u64) -> u64`: Nota resultante de subir `semitonos`; devuelve 128 si la nota o el desplazamiento salen del dominio o el resultado supera 127.
- `transponer_abajo(nota: u64, semitonos: u64) -> u64`: Nota resultante de bajar `semitonos`; devuelve 128 si la nota o el desplazamiento salen del dominio o el resultado quedaría bajo 0.
- `clase_de_altura(nota: u64) -> u64`: Posición de la nota en la octava, entre 0 y 11; devuelve 128 si la nota no es válida.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus08_transposicion_midi.transponer_arriba(60, 12)  // 72
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de aritmética de enteros acotada y de resto entre 12 de la división entera. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Dominio seguro: nota entre 0 y 127 y semitonos entre 0 y 127; fuera de ese dominio, o cuando la transposición saldría del rango 0 a 127, se devuelve el centinela 128. La resta solo se hace cuando los semitonos no superan la nota, así que no hay underflow, y la suma intermedia máxima es 127 + 127, sin overflow. El resto entre 12 solo se calcula con notas válidas.
