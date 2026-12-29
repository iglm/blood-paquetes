# salud_macronutrientes — Macronutrients

## Purpose
Grams from energy percentage, percentage contributed by a macro, protein per kilo as a parameter and educational fiber reference of 14 g per 1000 kcal. Original house code. Reference: Atwater factors 4/4/9; fiber 14 g/1000 kcal as a declared general educational reference. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn grams_from_percent(total_kcal: f64, percent: f64, kcal_per_g: f64) -> f64 fails { Error } {`
- `pub fn macro_percent(part_kcal: f64, total_kcal: f64) -> f64 fails { Error } {`
- `pub fn protein_grams(weight_kg: f64, grams_per_kg: f64) -> f64 {`
- `pub fn fiber_reference_g(total_kcal: f64) -> f64 {`
- `pub fn remaining_grams(target_g: f64, consumed_g: f64) -> f64 {`
- `pub fn distribution_sum(protein_pct: f64, carbs_pct: f64, fat_pct: f64) -> f64 {`

## Example
```blood
assert salud_macronutrientes.grams_from_percent(2000.0, 30.0, 4.0)? == 150.0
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
