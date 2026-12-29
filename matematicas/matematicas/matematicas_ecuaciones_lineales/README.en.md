# matematicas_ecuaciones_lineales — Linear equations

## Purpose
Solving one-unknown linear equations in their usual forms and reading slope and intercept from standard form. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `solve(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `solve_both(a: f64, b: f64, c: f64, d: f64) -> f64 fails { Error } {`
- `evaluate(a: f64, b: f64, x: f64) -> f64 {`
- `x_intercept(a: f64, b: f64) -> f64 fails { Error } {`
- `slope_standard(a: f64, b: f64) -> f64 fails { Error } {`
- `intercept_standard(b: f64, c: f64) -> f64 fails { Error } {`

## Example
```blood
assert matematicas_ecuaciones_lineales.solve(2.0, 3.0, 11.0)? == 4.0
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
