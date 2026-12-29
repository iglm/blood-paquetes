# Intervalo en semitonos entre notas MIDI (`mus05_intervalo_semitonos`)

## Propósito

Mide la distancia en semitonos entre dos notas MIDI, sin importar el orden, y su reducción a una sola octava (el intervalo simple): de do a sol hay 7 semitonos y una octava exacta son 12, que se reduce a 0. El unísono (la misma nota) no cuenta como octava exacta. Si alguna nota es mayor que 127, las funciones numéricas devuelven el centinela 999 y las booleanas devuelven falso.

## Funciones

- `intervalo_semitonos(a: u64, b: u64) -> u64`: Distancia absoluta en semitonos entre las notas, de 0 a 127; 999 si alguna es mayor que 127.
- `intervalo_simple_semitonos(a: u64, b: u64) -> u64`: Distancia reducida módulo 12, de 0 a 11; 999 si alguna nota es mayor que 127.
- `es_intervalo_ascendente(a: u64, b: u64) -> bool`: Verdadero si ambas notas son válidas y la segunda es más aguda que la primera.
- `es_octava_exacta(a: u64, b: u64) -> bool`: Verdadero si las notas difieren en un múltiplo positivo de 12 semitonos.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus05_intervalo_semitonos.intervalo_semitonos(60, 67)  // 7
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Notas MIDI de 0 a 127 en ambas entradas. La diferencia siempre resta la nota menor de la mayor, así que no hay underflow ni desbordamiento con ninguna entrada `u64`; el centinela 999 queda fuera de toda distancia real, cuyo máximo es 127.
