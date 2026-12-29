# matematicas_pitagoras — Pythagoras and distances

## Purpose
Hypotenuse, solved leg, right-triangle and integer Pythagorean triple checks, and Euclidean distances in two and three dimensions. Original house code. Standard geometric formulas from public mathematical knowledge; method reference: Python `math` module (PSF License v2), no code copied.

## Functions
- `hypotenuse(a: f64, b: f64) -> f64 {`
- `leg(hypotenuse_value: f64, other_leg: f64) -> f64 fails { Error } {`
- `is_right(a: f64, b: f64, c: f64, tolerance: f64) -> bool {`
- `is_triple(a: u64, b: u64, c: u64) -> bool {`
- `distance_2d(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 {`
- `distance_3d(x1: f64, y1: f64, z1: f64, x2: f64, y2: f64, z2: f64) -> f64 {`

## Example
```blood
assert matematicas_pitagoras.hypotenuse(3.0, 4.0) == 5.0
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
