# datos_regresion — Simple linear regression

## Purpose
Least-squares fit of a line y = intercept + slope times x, with prediction, R squared and mean squared error. Original code; method reference: Python `statistics.linear_regression` (PSF License v2), with no code copied.

## Functions
- `fit(xs, ys) -> Regression fails { Error }`
- `predict(regression, x) -> f64`
- `mean_squared_error(regression, xs, ys) -> f64 fails { Error }`

## Example
```blood
let reg = datos_regresion.fit([1.0, 2.0, 3.0], [2.0, 4.0, 6.0])?
assert reg.slope == 2.0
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
