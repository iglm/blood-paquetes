# salud_calorias — Calories

## Purpose
Food energy from macronutrients (4/4/9 kcal/g), kcal↔kJ conversion, MET expenditure and approximate weekly change with the educational 7700 kcal/kg constant, declared an approximation. Original house code. Reference: General Atwater factors 4/4/9 and standard MET definition; 7700 kcal/kg constant declared an educational approximation, not an individual prediction. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn kcal_from_macros(protein_g: f64, carbs_g: f64, fat_g: f64) -> f64 {`
- `pub fn kcal_to_kj(kcal: f64) -> f64 {`
- `pub fn kj_to_kcal(kj: f64) -> f64 {`
- `pub fn met_kcal(met: f64, weight_kg: f64, hours: f64) -> f64 {`
- `pub fn energy_balance(intake_kcal: f64, expenditure_kcal: f64) -> f64 {`
- `pub fn approx_weekly_change_kg(daily_delta_kcal: f64) -> f64 {`

## Example
```blood
assert salud_calorias.kcal_from_macros(50.0, 200.0, 60.0) == 1540.0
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
