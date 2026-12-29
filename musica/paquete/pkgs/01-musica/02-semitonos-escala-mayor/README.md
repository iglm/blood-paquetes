# Semitonos de la escala mayor (`mus02_semitonos_escala_mayor`)

## Propósito

Relaciona los grados de la escala mayor con su distancia en semitonos desde la tónica: el patrón tono-tono-semitono-tono-tono-tono-semitono da 0, 2, 4, 5, 7, 9 y 11 semitonos para los grados 1 a 7, y 12 para el grado 8, la octava. Un grado fuera de 1 a 8 devuelve el centinela 99, que no puede confundirse con una distancia real (máximo 12); una distancia que no corresponde a ningún grado devuelve 0, que no es un grado válido.

## Funciones

- `semitonos_grado_mayor(grado: u64) -> u64`: Semitonos desde la tónica hasta el grado (1 a 8); 99 si el grado está fuera de rango.
- `grado_desde_semitonos(semitonos: u64) -> u64`: Grado que está a esa distancia de la tónica; 0 si la distancia no es de la escala mayor.
- `semitonos_entre_grados(desde: u64, hasta: u64) -> u64`: Distancia absoluta en semitonos entre dos grados; 99 si alguno está fuera de rango.
- `es_grado_valido(grado: u64) -> bool`: Verdadero si el grado está entre 1 y 8.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus02_semitonos_escala_mayor.semitonos_grado_mayor(5)  // 7
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Grados de 1 a 8 y distancias de 0 a 12 semitonos. Fuera de ese dominio se devuelven los centinelas 99 o 0 documentados arriba; la resta entre grados siempre resta el menor del mayor, así que no hay underflow ni desbordamiento con ninguna entrada `u64`.
