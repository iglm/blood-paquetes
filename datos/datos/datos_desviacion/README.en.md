# datos_desviacion — Variance and deviation

## Purpose
Population and sample variance, standard deviation, mean absolute deviation, range and coefficient of variation. Original code; behaviour reference: Python `statistics.pvariance`, `variance`, `pstdev` and `stdev` (PSF License v2), with no code copied.

## Functions
- `variance_population(xs) -> f64 fails { Error }`
- `variance_sample(xs) -> f64 fails { Error }`
- `stddev_population(xs) -> f64 fails { Error }`
- `stddev_sample(xs) -> f64 fails { Error }`
- `mean_absolute_deviation(xs) -> f64 fails { Error }`
- `range(xs) -> f64 fails { Error }`
- `coefficient_of_variation(xs) -> f64 fails { Error }`

## Example
```blood
assert datos_desviacion.variance_population([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])? == 4.0
```
The example is verified in `lib_tests.blood` against known numeric values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, data and statistics lane of `iglm/blood-paquetes`, pending cold verification by a distinct account and integration by Muse 1. Own-code licence: MIT (repository LICENSE). Reference origin and licence declared above; no origin code was copied.
