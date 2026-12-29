# datos_percentiles — Percentiles and quartiles

## Purpose
Percentile with linear interpolation between closest ranks (NumPy's default method, declared), quartiles and interquartile range. Original code; method reference: `numpy.percentile` documentation (NumPy BSD-3-Clause licence), with no code copied.

## Functions
- `percentile(xs, p) -> f64 fails { Error }`
- `quartiles(xs) -> Quartiles fails { Error }`
- `iqr(xs) -> f64 fails { Error }`

## Example
```blood
assert datos_percentiles.percentile([1.0, 2.0, 3.0, 4.0], 50.0)? == 2.5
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
