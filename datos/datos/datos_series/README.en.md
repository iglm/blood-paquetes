# datos_series — Basic time series

## Purpose
Moving average, differences, percent changes, cumulative sum and simple exponential smoothing over an ordered series. Original code; method reference: pandas `rolling`, `diff`, `pct_change` and `cumsum` operations (BSD-3-Clause licence), with no code copied.

## Functions
- `moving_average(xs, window) -> Vec<f64> fails { Error }`
- `differences(xs) -> Vec<f64>`
- `percent_changes(xs) -> Vec<f64> fails { Error }`
- `cumulative_sum(xs) -> Vec<f64>`
- `exponential_smoothing(xs, alpha) -> Vec<f64> fails { Error }`

## Example
```blood
assert datos_series.moving_average([1.0, 2.0, 3.0, 4.0], 2)? == [1.5, 2.5, 3.5]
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
