# datos_mediana — Median and mode

## Purpose
Median (average of the two middle values for even counts), mode with smallest-value tie break, and midrange. Original code; behaviour reference: Python `statistics.median` and `statistics.mode` (PSF License v2), with no code copied.

## Functions
- `median(xs) -> f64 fails { Error }`
- `mode(xs) -> f64 fails { Error }`
- `midrange(xs) -> f64 fails { Error }`

## Example
```blood
assert datos_mediana.median([3.0, 1.0, 2.0])? == 2.0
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
