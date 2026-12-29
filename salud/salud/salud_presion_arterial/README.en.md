# salud_presion_arterial — Blood pressure reference ranges

## Purpose
AHA adult reference category code (0 normal <120 and <80; 1 elevated 120–129 and <80; 2 stage 1: 130–139 or 80–89; 3 stage 2: ≥140 or ≥90; 4 severe >180 and/or >120), pulse pressure, mean arterial pressure and reading average. One reading does not diagnose. Original house code. Reference: AHA/ACC categories verified 2026-12-29 at https://www.heart.org/en/health-topics/high-blood-pressure/the-facts-about-high-blood-pressure No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn category_code(systolic: f64, diastolic: f64) -> i64 {`
- `pub fn pulse_pressure(systolic: f64, diastolic: f64) -> f64 {`
- `pub fn mean_arterial_pressure(systolic: f64, diastolic: f64) -> f64 {`
- `pub fn average_readings(values: [f64]) -> f64 fails { Error } {`
- `pub fn systolic_variation(values: [f64]) -> f64 fails { Error } {`

## Example
```blood
assert salud_presion_arterial.category_code(110.0, 70.0) == 0
```
The example is verified in `lib_tests.blood` with known numeric values.

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, health and body lane (wave 4) of `iglm/blood-paquetes`, pending cold verification by a distinct account and integration by Muse 1. Own code license: MIT (repository LICENSE). Source and reference license declared above; no source code copied.
