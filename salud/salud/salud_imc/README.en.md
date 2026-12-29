# salud_imc — Body mass index

## Purpose
Adult BMI (kg/m²), WHO reference category code (0 underweight <18.5; 1 normal 18.5–<25; 2 overweight 25–<30; 3 obesity ≥30), reference weight range and distance to it. Original house code. Reference: WHO adult BMI classification, verified 2026-12-29 at https://www.who.int/data/nutrition/nlis/info/malnutrition-in-women No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn bmi(weight_kg: f64, height_m: f64) -> f64 fails { Error } {`
- `pub fn category_code(value: f64) -> i64 {`
- `pub fn reference_weight_low(height_m: f64) -> f64 {`
- `pub fn reference_weight_high(height_m: f64) -> f64 {`
- `pub fn distance_to_reference(weight_kg: f64, height_m: f64) -> f64 {`
- `pub fn bmi_prime(value: f64) -> f64 {`

## Example
```blood
assert salud_imc.category_code(salud_imc.bmi(70.0, 1.75)?) == 1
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
