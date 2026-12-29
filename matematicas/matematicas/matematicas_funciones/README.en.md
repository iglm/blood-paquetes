# matematicas_funciones — Functions

## Purpose
Evaluating linear, quadratic and polynomial functions by Horner, composition and inverse of linear functions, exponential and logarithm in a declared base. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `linear(a: f64, b: f64, x: f64) -> f64 {`
- `quadratic(a: f64, b: f64, c: f64, x: f64) -> f64 {`
- `polynomial(coeffs: [f64], x: f64) -> f64 fails { Error } {`
- `compose_linear(a1: f64, b1: f64, a2: f64, b2: f64, x: f64) -> f64 {`
- `inverse_linear(a: f64, b: f64, y: f64) -> f64 fails { Error } {`
- `exponential(base: f64, x: f64) -> f64 {`
- `logarithm(base: f64, x: f64) -> f64 fails { Error } {`

## Example
```blood
assert matematicas_funciones.polynomial([2.0, 0.0 - 3.0, 1.0], 2.0)? == 3.0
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
