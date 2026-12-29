# salud_glucosa — Glucose reference ranges

## Purpose
ADA fasting reference codes (0 <100 mg/dL; 1: 100–125; 2: ≥126), A1C code (0 <5.7%; 1: 5.7–6.4%; 2: ≥6.5%), mg/dL↔mmol/L conversion and estimated average glucose from A1C. A single value does not diagnose. Original house code. Reference: ADA ranges verified 2026-12-29 at https://diabetes.org/about-diabetes/diagnosis No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn fasting_category_code(mg_dl: f64) -> i64 {`
- `pub fn a1c_category_code(percent: f64) -> i64 {`
- `pub fn mgdl_to_mmol(mg_dl: f64) -> f64 {`
- `pub fn mmol_to_mgdl(mmol_l: f64) -> f64 {`
- `pub fn estimated_average_glucose(a1c_percent: f64) -> f64 {`
- `pub fn two_hour_category_code(mg_dl: f64) -> i64 {`

## Example
```blood
assert salud_glucosa.fasting_category_code(90.0) == 0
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
