# matematicas_volumenes — Volumes

## Purpose
Volumes of cube, box, cylinder, sphere, cone, pyramid, triangular prism and torus with the standard formulas. Original house code. Standard geometric formulas from public mathematical knowledge; method reference: Python `math` module (PSF License v2), no code copied.

## Functions
- `cube(side: f64) -> f64 {`
- `box_volume(length: f64, width: f64, height: f64) -> f64 {`
- `cylinder(radius: f64, height: f64) -> f64 {`
- `sphere(radius: f64) -> f64 {`
- `cone(radius: f64, height: f64) -> f64 {`
- `pyramid(base_area: f64, height: f64) -> f64 {`
- `triangular_prism(base: f64, triangle_height: f64, length: f64) -> f64 {`
- `torus(major_radius: f64, minor_radius: f64) -> f64 {`

## Example
```blood
assert matematicas_volumenes.cube(3.0) == 27.0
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
