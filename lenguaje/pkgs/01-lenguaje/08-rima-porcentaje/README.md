# Porcentaje de rima (`len08_rima_porcentaje`)

## Propósito

Mide qué proporción de los pares de versos de un poema riman entre sí: el porcentaje entero de pares rimados sobre pares totales, con redondeo mitad arriba, cuántos pares quedan sin rima y si los pares rimados son mayoría. Si el total de pares es cero, el porcentaje devuelto es 0 y no hay mayoría rimada, para evitar una división por cero.

## Funciones

- `porcentaje(pares_rimados: u64, pares_totales: u64) -> u64`: Porcentaje entero de pares rimados, calculado como `pares_rimados * 100 / pares_totales` con redondeo mitad arriba (12.5 sube a 13). Devuelve 0 si `pares_totales` es 0.
- `sin_rima(pares_rimados: u64, pares_totales: u64) -> u64`: Pares que no riman, `pares_totales - pares_rimados`, con suelo en 0 si los rimados igualan o superan el total.
- `mayoria_rimada(pares_rimados: u64, pares_totales: u64) -> bool`: Devuelve `true` cuando los pares rimados superan la mitad de los pares totales.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len08_rima_porcentaje.porcentaje(18, 20)  // 90
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de proporción y aritmética racional exacta de `fractions` y de promedio de `statistics`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario normal (conteos de pares de versos, con pares rimados menores o iguales que los pares totales para que el porcentaje quede entre 0 y 100); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
