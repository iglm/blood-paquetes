# Clase de altura de una nota MIDI (`mus04_clase_altura_midi`)

## Propósito

Reduce una nota MIDI a su clase de altura, el resto de dividirla entre 12: 0 es do, 1 es do sostenido y así hasta 11, que es si, sin importar la octava. Las clases 1, 3, 6, 8 y 10 son las teclas negras del piano y las demás clases válidas son teclas blancas. Una nota mayor que 127 o una clase mayor que 11 devuelve el centinela 99 en las funciones numéricas y falso en las booleanas.

## Funciones

- `clase_altura_midi(nota: u64) -> u64`: Clase de altura de la nota, de 0 (do) a 11 (si); 99 si la nota es mayor que 127.
- `es_tecla_negra(clase: u64) -> bool`: Verdadero si la clase es 1, 3, 6, 8 o 10.
- `es_tecla_blanca(clase: u64) -> bool`: Verdadero si la clase es válida (0 a 11) y no es tecla negra.
- `transponer_clase(clase: u64, semitonos: u64) -> u64`: Clase resultante de subirla esos semitonos, con vuelta módulo 12; 99 si la clase es mayor que 11.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus04_clase_altura_midi.clase_altura_midi(69)  // 9
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Notas MIDI de 0 a 127 y clases de 0 a 11; la transposición acepta cualquier número de semitonos porque primero lo reduce módulo 12, así que la suma intermedia nunca pasa de 22 y no hay desbordamiento con ninguna entrada `u64`. El centinela 99 queda fuera de toda clase real.
