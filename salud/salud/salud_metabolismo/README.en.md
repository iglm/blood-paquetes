# salud_metabolismo — Basal metabolic rate

## Purpose
Educational basal metabolic rate estimates (Mifflin-St Jeor and revised Harris-Benedict) and total expenditure with an activity factor parameter (codes 0–4: 1.2, 1.375, 1.55, 1.725, 1.9). Population estimates, not individual measurement. Original house code. Reference: Published Mifflin-St Jeor (1990) and revised Harris-Benedict equations, standard reference method; generic activity factors declared as parameters. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn bmr_mifflin_male(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn bmr_mifflin_female(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn bmr_harris_male(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn bmr_harris_female(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn activity_factor(code: i64) -> f64 fails { Error } {`
- `pub fn tdee(bmr: f64, factor: f64) -> f64 {`

## Example
```blood
assert salud_metabolismo.bmr_mifflin_male(70.0, 175.0, 30.0) == 1648.75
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
