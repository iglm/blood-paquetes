# datos_promedios — Averages

## Purpose
Arithmetic, weighted, harmonic and geometric means, plus sum. Original code; behaviour reference: Python `statistics` module (PSF License v2), with no code copied. Harmonic and geometric means require positive values.

## Functions
- `sum(xs) -> f64`
- `mean(xs) -> f64 fails { Error }`
- `weighted_mean(xs, weights) -> f64 fails { Error }`
- `harmonic_mean(xs) -> f64 fails { Error }`
- `geometric_mean(xs) -> f64 fails { Error }`

## Example
```blood
assert datos_promedios.mean([2.0, 4.0, 9.0])? == 5.0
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
