# matematicas_pendiente — Slope of a line

## Purpose
Slope and intercept from two points, inclination angle, parallelism and perpendicularity with tolerance, distance from a point to a line, and midpoint. Original house code. Standard geometric formulas from public mathematical knowledge; method reference: Python `math` module (PSF License v2), no code copied.

## Functions
- `slope(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 fails { Error } {`
- `intercept(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 fails { Error } {`
- `angle_degrees(m: f64) -> f64 {`
- `are_parallel(m1: f64, m2: f64, tolerance: f64) -> bool {`
- `are_perpendicular(m1: f64, m2: f64, tolerance: f64) -> bool {`
- `distance_point_line(px: f64, py: f64, a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `midpoint(x1: f64, y1: f64, x2: f64, y2: f64) -> Point {`

## Example
```blood
assert matematicas_pendiente.slope(1.0, 2.0, 3.0, 8.0)? == 3.0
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
