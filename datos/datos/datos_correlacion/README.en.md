# datos_correlacion — Correlation

## Purpose
Pearson correlation, population and sample covariance, and Spearman correlation with average ranks for ties. Original code; method reference: Python `statistics.correlation` and `statistics.covariance` (PSF License v2), with no code copied.

## Functions
- `pearson(xs, ys) -> f64 fails { Error }`
- `covariance_population(xs, ys) -> f64 fails { Error }`
- `covariance_sample(xs, ys) -> f64 fails { Error }`
- `spearman(xs, ys) -> f64 fails { Error }`

## Example
```blood
assert datos_correlacion.pearson([1.0, 2.0, 3.0], [2.0, 4.0, 6.0])? == 1.0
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
