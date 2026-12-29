# datos_limpieza — Data cleaning

## Purpose
Trims cell spaces, drops empty rows, removes numeric duplicates preserving order, fills missing values with the mean, clamps values to a range and removes interquartile-range outliers. Original code; method reference: pandas cleaning operations (BSD-3-Clause licence), with no code copied.

## Functions
- `trim_cells(rows) -> Vec<Vec<str>>`
- `drop_empty_rows(rows) -> Vec<Vec<str>>`
- `dedupe_numbers(xs) -> Vec<f64>`
- `fill_missing_mean(xs) -> Vec<f64>`
- `clamp_values(xs, lo, hi) -> Vec<f64>`
- `remove_outliers_iqr(xs) -> Vec<f64>`

## Example
```blood
assert datos_limpieza.dedupe_numbers([1.0, 2.0, 1.0]) == [1.0, 2.0]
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
