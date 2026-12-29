# matematicas_proporcionalidad — Proportionality

## Purpose
Detection of direct and inverse proportionality between two series with a declared tolerance, constant of proportionality and ratio of two quantities. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `ratio(a: f64, b: f64) -> f64 fails { Error } {`
- `constant(xs: [f64], ys: [f64]) -> f64 fails { Error } {`
- `is_direct(xs: [f64], ys: [f64], tolerance: f64) -> bool fails { Error } {`
- `is_inverse(xs: [f64], ys: [f64], tolerance: f64) -> bool fails { Error } {`
- `scale(value: f64, factor: f64) -> f64 {`

## Example
```blood
assert matematicas_proporcionalidad.is_direct([1.0, 2.0], [2.5, 5.0], 0.000001)?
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
