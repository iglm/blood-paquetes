# Notas de una tríada (`mus09_notas_triada`)

## Propósito

Construye las tres notas de una tríada sobre una raíz MIDI según su tipo: 0 mayor (intervalos 0, 4 y 7 semitonos), 1 menor (0, 3 y 7), 2 disminuida (0, 3 y 6) y 3 aumentada (0, 4 y 8). La posición 0 es la raíz, la 1 la tercera y la 2 la quinta. Las entradas inválidas o las notas que superarían 127 devuelven el centinela 128.

## Funciones

- `es_tipo_valido(tipo: u64) -> bool`: Verdadero si `tipo` está entre 0 y 3.
- `intervalo_tercera(tipo: u64) -> u64`: Semitonos de la raíz a la tercera según el tipo; devuelve 128 si el tipo no es válido.
- `intervalo_quinta(tipo: u64) -> u64`: Semitonos de la raíz a la quinta según el tipo; devuelve 128 si el tipo no es válido.
- `nota_triada(raiz: u64, tipo: u64, posicion: u64) -> u64`: Nota MIDI de la posición pedida; devuelve 128 si la raíz, el tipo o la posición salen del dominio o la nota supera 127.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus09_notas_triada.nota_triada(60, 0, 2)  // 67
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de selección por casos y aritmética de enteros acotada de la biblioteca estándar. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Dominio seguro: raíz entre 0 y 127, tipo entre 0 y 3 y posición entre 0 y 2; fuera de ese dominio se devuelve el centinela 128, igual que cuando la tercera o la quinta superarían 127. La suma intermedia máxima es 127 + 8, sin overflow, y no hay divisiones ni restas.
