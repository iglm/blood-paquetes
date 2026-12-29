# Década de un año (`his02_decada_de_ano`)

## Propósito

Ubica un año dentro de su década calendario: la década de 2026 va de 2020 a 2029, y la de 1999 va de 1990 a 1999. También da un índice de década (año dividido por 10) y permite saber si un año abre su década. El año 0 se trata como borde: su década formal va de 0 a 9, pero no se considera año inicial válido.

## Funciones

- `primer_ano_decada(ano: u64) -> u64`: Primer año de la década calendario de `ano` (por ejemplo, 2020 para 2026).
- `ultimo_ano_decada(ano: u64) -> u64`: Último año de la década calendario de `ano` (por ejemplo, 2029 para 2026).
- `indice_decada(ano: u64) -> u64`: Índice de la década, `ano / 10` con división entera (por ejemplo, 202 para 2026).
- `es_primer_ano_decada(ano: u64) -> bool`: Devuelve `true` si `ano` es positivo y abre su década; `false` para el año 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
his02_decada_de_ano.primer_ano_decada(2026)  // 2020
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto (`divmod`) de la aritmética de enteros y de fechas del módulo `datetime`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Años históricos habituales; la suma de 9 al primer año de la década supone años lejos de 2^64-1.
