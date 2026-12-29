# datos_filtros — Row and number filters

## Purpose
Filters rows by a condition on one column (greater, less, numeric equal, text equal, text contains) and numbers by threshold or range. Non-numeric cells never pass a numeric condition. Original code; reference: Python list comprehensions and `filter` (PSF License v2), with no code copied.

## Functions
- `filter_rows(rows, column, condition) -> Vec<Vec<str>>`
- `count_rows(rows, column, condition) -> u64`
- `above(xs, threshold) -> Vec<f64>`
- `between(xs, lo, hi) -> Vec<f64>`

## Example
```blood
let kept = datos_filtros.above([1.0, 5.0, 3.0], 2.0)
assert kept == [5.0, 3.0]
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
