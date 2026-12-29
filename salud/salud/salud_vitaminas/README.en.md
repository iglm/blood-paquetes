# salud_vitaminas — Vitamins, generic references

## Purpose
Percentage of a daily reference passed as a parameter, remainder to the reference, servings to reach it and ratio to an upper limit also passed as a parameter. Does not freeze age/sex tables or recommend supplements. Original house code. Reference: Generic percent-of-reference method; reference and limit values are parameters the user must verify in a current official source. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn percent_of_reference(amount: f64, reference: f64) -> f64 fails { Error } {`
- `pub fn remaining_to_reference(amount: f64, reference: f64) -> f64 {`
- `pub fn servings_needed(target: f64, per_serving: f64) -> f64 fails { Error } {`
- `pub fn upper_limit_ratio(amount: f64, upper_limit: f64) -> f64 fails { Error } {`
- `pub fn weekly_average(values: [f64]) -> f64 fails { Error } {`
- `pub fn iu_to_mcg_vitamin_d(iu: f64) -> f64 {`

## Example
```blood
assert salud_vitaminas.percent_of_reference(45.0, 90.0)? == 50.0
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
