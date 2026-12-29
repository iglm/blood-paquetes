# datos_correlacion — Correlación

## Propósito
Correlación de Pearson, covarianza poblacional y muestral, y correlación de Spearman con rangos promedio en empates. Código original; referencia de método: `statistics.correlation` y `statistics.covariance` de Python (PSF License v2), sin copiar código.

## Funciones
- `pearson(xs, ys) -> f64 fails { Error }`
- `covariance_population(xs, ys) -> f64 fails { Error }`
- `covariance_sample(xs, ys) -> f64 fails { Error }`
- `spearman(xs, ys) -> f64 fails { Error }`

## Ejemplo
```blood
assert datos_correlacion.pearson([1.0, 2.0, 3.0], [2.0, 4.0, 6.0])? == 1.0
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
