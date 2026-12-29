# datos_filtros — Filtros de filas y números

## Propósito
Filtra filas por una condición sobre una columna (mayor, menor, igual numérico, igual texto, contiene texto) y números por umbral o rango. Las celdas no numéricas no pasan una condición numérica. Código original; referencia: comprensión de listas y `filter` de Python (PSF License v2), sin copiar código.

## Funciones
- `filter_rows(rows, column, condition) -> Vec<Vec<str>>`
- `count_rows(rows, column, condition) -> u64`
- `above(xs, threshold) -> Vec<f64>`
- `between(xs, lo, hi) -> Vec<f64>`

## Ejemplo
```blood
let kept = datos_filtros.above([1.0, 5.0, 3.0], 2.0)
assert kept == [5.0, 3.0]
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril datos y estadística de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
