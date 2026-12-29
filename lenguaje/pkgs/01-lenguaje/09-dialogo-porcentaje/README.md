# Porcentaje de diálogo (`len09_dialogo_porcentaje`)

## Propósito

Mide qué proporción de un texto narrativo o teatral es diálogo: el porcentaje entero de líneas de diálogo sobre líneas totales, con redondeo mitad arriba, cuántas líneas quedan de narración y si el diálogo predomina sobre la narración. Si el total de líneas es cero, el porcentaje devuelto es 0 y el diálogo no predomina, para evitar una división por cero.

## Funciones

- `porcentaje(lineas_dialogo: u64, lineas_totales: u64) -> u64`: Porcentaje entero de diálogo, calculado como `lineas_dialogo * 100 / lineas_totales` con redondeo mitad arriba (37.5 sube a 38). Devuelve 0 si `lineas_totales` es 0.
- `narracion(lineas_dialogo: u64, lineas_totales: u64) -> u64`: Líneas que no son diálogo, `lineas_totales - lineas_dialogo`, con suelo en 0 si el diálogo iguala o supera el total.
- `predomina_dialogo(lineas_dialogo: u64, lineas_totales: u64) -> bool`: Devuelve `true` cuando las líneas de diálogo superan la mitad de las líneas totales.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len09_dialogo_porcentaje.porcentaje(45, 60)  // 75
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de proporción y aritmética racional exacta de `fractions` y de promedio de `statistics`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario normal (conteos de líneas de un cuento, una novela o una obra de teatro, con líneas de diálogo menores o iguales que las líneas totales para que el porcentaje quede entre 0 y 100); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
