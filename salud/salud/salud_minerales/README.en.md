# salud_minerales — Minerals, generic references

## Purpose
Mineral percent of reference as a parameter, sodium↔salt with declared approximate 2.5 factor, servings and weekly average. Does not freeze tables or recommend supplements. Original house code. Reference: Generic parameterized method; sodium-salt factor 2.5 declared an educational approximation. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn mineral_percent_of_reference(amount: f64, reference: f64) -> f64 fails { Error } {`
- `pub fn sodium_to_salt_g(sodium_g: f64) -> f64 {`
- `pub fn salt_to_sodium_g(salt_g: f64) -> f64 {`
- `pub fn mineral_servings_needed(target: f64, per_serving: f64) -> f64 fails { Error } {`
- `pub fn mineral_weekly_average(values: [f64]) -> f64 fails { Error } {`
- `pub fn mg_to_g(mg: f64) -> f64 {`

## Example
```blood
assert salud_minerales.sodium_to_salt_g(2.0) == 5.0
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
