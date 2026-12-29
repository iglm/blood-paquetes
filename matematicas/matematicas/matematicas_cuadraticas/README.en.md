# matematicas_cuadraticas — Quadratic equations

## Purpose
Discriminant, real roots with count, vertex, and sum and product of roots of a quadratic, declaring the no-real-roots case instead of inventing them. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `discriminant(a: f64, b: f64, c: f64) -> f64 {`
- `roots(a: f64, b: f64, c: f64) -> Roots fails { Error } {`
- `vertex_x(a: f64, b: f64) -> f64 fails { Error } {`
- `evaluate(a: f64, b: f64, c: f64, x: f64) -> f64 {`
- `vertex_y(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `sum_of_roots(a: f64, b: f64) -> f64 fails { Error } {`
- `product_of_roots(a: f64, c: f64) -> f64 fails { Error } {`

## Example
```blood
assert matematicas_cuadraticas.roots(1.0, 0.0 - 5.0, 6.0)?.first == 2.0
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
