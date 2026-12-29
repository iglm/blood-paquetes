# datos_percentiles — Percentiles y cuartiles

## Propósito
Percentil con interpolación lineal entre rangos más cercanos (método por defecto de NumPy, declarado), cuartiles y rango intercuartílico. Código original; referencia de método: documentación de `numpy.percentile` (licencia BSD-3-Clause de NumPy), sin copiar código.

## Funciones
- `percentile(xs, p) -> f64 fails { Error }`
- `quartiles(xs) -> Quartiles fails { Error }`
- `iqr(xs) -> f64 fails { Error }`

## Ejemplo
```blood
assert datos_percentiles.percentile([1.0, 2.0, 3.0, 4.0], 50.0)? == 2.5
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
