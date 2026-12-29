# matematicas_regresion_avanzada — Advanced regression and correlation

## Purpose
Advanced version, distinct from wave 1 simple regression and correlation: weighted least squares, through-origin regression, standard errors of slope and intercept, adjusted R squared, correlation t statistic and residual diagnostics. Declared fusion of this wave's linear regression and correlation topics into one package so as not to duplicate `datos_regresion` or `datos_correlacion`. Original house code. Method reference: Python `statistics` (PSF License v2) and NumPy weighted least squares (BSD-3-Clause), no code copied. Distinct from wave 1 `datos_regresion` and `datos_correlacion`, which carry the simple fit and Pearson/Spearman.

## Functions
- `fit_advanced(xs: [f64], ys: [f64]) -> AdvancedFit fails { Error } {`
- `weighted_fit(xs: [f64], ys: [f64], weights: [f64]) -> WeightedFit fails { Error } {`
- `through_origin(xs: [f64], ys: [f64]) -> f64 fails { Error } {`
- `correlation_t_stat(r: f64, n: u64) -> f64 fails { Error } {`
- `durbin_watson(residuals: [f64]) -> f64 fails { Error } {`
- `max_abs_residual(xs: [f64], ys: [f64], slope: f64, intercept: f64) -> f64 fails { Error } {`

## Example
```blood
let fit = matematicas_regresion_avanzada.fit_advanced([1.0, 2.0, 3.0, 4.0], [2.0, 4.0, 5.0, 8.0])?
assert fit.slope > 1.8
```
The example is verified in `lib_tests.blood` against known numeric values.

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, mathematics and advanced statistics lane (wave 3) of `iglm/blood-paquetes`, pending cold verification by a distinct account and integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared above; no origin code was copied.
