# matematicas_trigonometria — Basic trigonometry

## Purpose
Degree-radian conversion, trigonometric ratios in degrees, laws of sines and cosines, and triangle area from two sides and the included angle. Original house code. Standard geometric formulas from public mathematical knowledge; method reference: Python `math` module (PSF License v2), no code copied.

## Functions
- `to_radians(degrees: f64) -> f64 {`
- `to_degrees(radians: f64) -> f64 {`
- `sin_deg(degrees: f64) -> f64 {`
- `cos_deg(degrees: f64) -> f64 {`
- `tan_deg(degrees: f64) -> f64 {`
- `law_of_cosines_side(a: f64, b: f64, included_angle_degrees: f64) -> f64 {`
- `law_of_cosines_angle_deg(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `law_of_sines_side(a: f64, angle_a_degrees: f64, angle_b_degrees: f64) -> f64 fails { Error } {`
- `triangle_area_sas(a: f64, b: f64, included_angle_degrees: f64) -> f64 {`

## Example
```blood
assert matematicas_trigonometria.sin_deg(30.0) > 0.49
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
