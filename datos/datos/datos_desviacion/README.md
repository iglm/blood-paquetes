# datos_desviacion — Varianza y desviación

## Propósito
Varianza poblacional y muestral, desviación estándar, desviación absoluta media, rango y coeficiente de variación. Código original; referencia de comportamiento: `statistics.pvariance`, `variance`, `pstdev` y `stdev` de Python (PSF License v2), sin copiar código.

## Funciones
- `variance_population(xs) -> f64 fails { Error }`
- `variance_sample(xs) -> f64 fails { Error }`
- `stddev_population(xs) -> f64 fails { Error }`
- `stddev_sample(xs) -> f64 fails { Error }`
- `mean_absolute_deviation(xs) -> f64 fails { Error }`
- `range(xs) -> f64 fails { Error }`
- `coefficient_of_variation(xs) -> f64 fails { Error }`

## Ejemplo
```blood
assert datos_desviacion.variance_population([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])? == 4.0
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
