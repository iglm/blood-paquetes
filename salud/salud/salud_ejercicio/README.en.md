# salud_ejercicio — Exercise sets

## Purpose
Training volume (sets×reps×load), Epley-estimated 1RM declared an estimate, density, percentage progression and weekly sets. Does not prescribe individual training. Original house code. Reference: Published Epley equation as an estimate; standard volume arithmetic. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn volume_load(sets: f64, reps: f64, load_kg: f64) -> f64 {`
- `pub fn one_rep_max_epley(load_kg: f64, reps: f64) -> f64 {`
- `pub fn load_at_percent(one_rep_max: f64, percent: f64) -> f64 {`
- `pub fn training_density(volume: f64, minutes: f64) -> f64 fails { Error } {`
- `pub fn progression_load(load_kg: f64, percent_increase: f64) -> f64 {`
- `pub fn weekly_sets(sessions: [f64]) -> f64 fails { Error } {`

## Example
```blood
assert salud_ejercicio.volume_load(4.0, 8.0, 60.0) == 1920.0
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
