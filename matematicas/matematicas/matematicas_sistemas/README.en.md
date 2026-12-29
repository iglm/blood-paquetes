# matematicas_sistemas — 2x2 systems

## Purpose
Linear systems of two equations and two unknowns by Cramer's rule, classified as unique, none or infinitely many solutions. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `determinant(a: f64, b: f64, c: f64, d: f64) -> f64 {`
- `solve(a: f64, b: f64, e: f64, c: f64, d: f64, f: f64) -> Solution fails { Error } {`
- `has_unique(a: f64, b: f64, c: f64, d: f64) -> bool {`
- `classify(a: f64, b: f64, e: f64, c: f64, d: f64, f: f64) -> u64 {`

## Example
```blood
assert matematicas_sistemas.classify(1.0, 1.0, 2.0, 2.0, 2.0, 4.0) == 2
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
