# Sílabas por verso (`len07_silabas_por_verso`)

## Propósito

Ayuda a revisar la métrica de un poema: el promedio de sílabas por verso con redondeo mitad arriba, la diferencia absoluta entre las sílabas de un verso y el objetivo métrico (por ejemplo, 11 en un endecasílabo u 8 en un octosílabo), y si el verso encaja en el objetivo, exacto o dentro de una tolerancia. Si el número de versos es cero, el promedio devuelto es 0 para evitar una división por cero.

## Funciones

- `promedio(total_silabas: u64, versos: u64) -> u64`: Sílabas por verso, calculado como `total_silabas / versos` con redondeo mitad arriba (7.5 sube a 8). Devuelve 0 si `versos` es 0.
- `diferencia(silabas: u64, objetivo: u64) -> u64`: Diferencia absoluta entre las sílabas contadas y el objetivo, siempre mayor o igual que 0.
- `encaja(silabas: u64, objetivo: u64) -> bool`: Devuelve `true` cuando las sílabas coinciden exactamente con el objetivo.
- `encaja_con_tolerancia(silabas: u64, objetivo: u64, tolerancia: u64) -> bool`: Devuelve `true` cuando la diferencia contra el objetivo no supera la tolerancia admitida.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len07_silabas_por_verso.encaja(11, 11)  // true
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario normal (conteos de sílabas y versos, objetivos métricos y tolerancias pequeñas); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
