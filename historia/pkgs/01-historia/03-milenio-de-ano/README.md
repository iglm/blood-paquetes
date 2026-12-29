# Milenio de un año (`his03_milenio_de_ano`)

## Propósito

Determina a qué milenio pertenece un año de la era común y los años inicial y final de un milenio dado. El primer milenio va del año 1 al 1000, el segundo del 1001 al 2000 y el tercero del 2001 al 3000; por eso el año 2000 todavía pertenece al segundo milenio. El año 0 no existe en esta convención y devuelve 0, igual que un milenio 0 en las funciones de rango.

## Funciones

- `milenio_de_ano(ano: u64) -> u64`: Milenio al que pertenece `ano`; devuelve 0 si `ano` es 0.
- `primer_ano_milenio(milenio: u64) -> u64`: Primer año del milenio dado; devuelve 0 si `milenio` es 0.
- `ultimo_ano_milenio(milenio: u64) -> u64`: Último año del milenio dado; devuelve 0 si `milenio` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his03_milenio_de_ano.milenio_de_ano(2026)  // 3
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética de enteros y de fechas del módulo `datetime`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años y milenios históricos habituales (año 1 en adelante, milenios acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
