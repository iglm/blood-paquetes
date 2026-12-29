# datos_series — Series de tiempo básicas

## Propósito
Promedio móvil, diferencias, cambios porcentuales, suma acumulada y suavizado exponencial simple sobre una serie ordenada. Código original; referencia de método: operaciones `rolling`, `diff`, `pct_change` y `cumsum` de pandas (licencia BSD-3-Clause), sin copiar código.

## Funciones
- `moving_average(xs, window) -> Vec<f64> fails { Error }`
- `differences(xs) -> Vec<f64>`
- `percent_changes(xs) -> Vec<f64> fails { Error }`
- `cumulative_sum(xs) -> Vec<f64>`
- `exponential_smoothing(xs, alpha) -> Vec<f64> fails { Error }`

## Ejemplo
```blood
assert datos_series.moving_average([1.0, 2.0, 3.0, 4.0], 2)? == [1.5, 2.5, 3.5]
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
