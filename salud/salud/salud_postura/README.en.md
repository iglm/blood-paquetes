# salud_postura — Posture

## Purpose
Educational posture geometry: angular deviation from a target parameter, forward-head moment (mass·g·offset), checklist score and sitting breaks. Does not assess or treat pain. Original house code. Reference: Basic geometry and mechanics with g=9.81; angular targets as parameters. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn angle_deviation(measured_deg: f64, target_deg: f64) -> f64 {`
- `pub fn head_forward_moment(mass_kg: f64, offset_m: f64) -> f64 {`
- `pub fn checklist_score_percent(passed: f64, total: f64) -> f64 fails { Error } {`
- `pub fn sitting_breaks(sitting_minutes: f64, interval_minutes: f64) -> f64 fails { Error } {`
- `pub fn screen_distance_ratio(distance_cm: f64, screen_height_cm: f64) -> f64 fails { Error } {`
- `pub fn symmetry_difference_percent(left: f64, right: f64) -> f64 fails { Error } {`

## Example
```blood
assert salud_postura.angle_deviation(105.0, 90.0) == 15.0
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
