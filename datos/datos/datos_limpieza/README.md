# datos_limpieza — Limpieza de datos

## Propósito
Recorta espacios en celdas, descarta filas vacías, elimina duplicados numéricos conservando orden, rellena faltantes con la media, limita valores a un rango y quita atípicos por rango intercuartílico. Código original; referencia de método: operaciones de limpieza de pandas (licencia BSD-3-Clause), sin copiar código.

## Funciones
- `trim_cells(rows) -> Vec<Vec<str>>`
- `drop_empty_rows(rows) -> Vec<Vec<str>>`
- `dedupe_numbers(xs) -> Vec<f64>`
- `fill_missing_mean(xs) -> Vec<f64>`
- `clamp_values(xs, lo, hi) -> Vec<f64>`
- `remove_outliers_iqr(xs) -> Vec<f64>`

## Ejemplo
```blood
assert datos_limpieza.dedupe_numbers([1.0, 2.0, 1.0]) == [1.0, 2.0]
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
