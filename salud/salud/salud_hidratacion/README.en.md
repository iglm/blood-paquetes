# salud_hidratacion — Hydration

## Purpose
Estimated daily water with ml per kilo as a parameter, glasses, sweat loss from mass difference and replacement percentage. Educational estimate; real needs vary. Original house code. Reference: Generic ml/kg method declared as a parameter, without freezing a single recommendation. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn water_ml(weight_kg: f64, ml_per_kg: f64) -> f64 {`
- `pub fn glasses(total_ml: f64, glass_ml: f64) -> f64 fails { Error } {`
- `pub fn sweat_loss_l(before_kg: f64, after_kg: f64, intake_l: f64, urine_l: f64) -> f64 {`
- `pub fn replacement_percent(drunk_ml: f64, lost_ml: f64) -> f64 fails { Error } {`
- `pub fn hourly_rate_ml(total_ml: f64, hours: f64) -> f64 fails { Error } {`
- `pub fn dehydration_percent(before_kg: f64, after_kg: f64) -> f64 fails { Error } {`

## Example
```blood
assert salud_hidratacion.water_ml(70.0, 35.0) == 2450.0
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
