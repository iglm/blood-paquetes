# matematicas_perimetros — Perimeters

## Purpose
Perimeters of rectangle, triangle and regular polygon, circumference, arc length, and ellipse perimeter by Ramanujan's approximation declared as an approximation. Original house code. Standard geometric formulas from public mathematical knowledge; method reference: Python `math` module (PSF License v2), no code copied.

## Functions
- `rectangle(base: f64, height: f64) -> f64 {`
- `triangle(a: f64, b: f64, c: f64) -> f64 {`
- `circumference(radius: f64) -> f64 {`
- `arc(radius: f64, angle_radians: f64) -> f64 {`
- `regular_polygon(sides: u64, side: f64) -> f64 fails { Error } {`
- `ellipse_ramanujan(a: f64, b: f64) -> f64 {`

## Example
```blood
assert matematicas_perimetros.rectangle(3.0, 4.0) == 14.0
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
