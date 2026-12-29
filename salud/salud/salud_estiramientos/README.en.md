# salud_estiramientos — Stretching

## Purpose
Total hold time, range of motion, flexibility gain percentage, weekly minutes and symmetry difference. Does not treat injuries. Original house code. Reference: Generic time and angle arithmetic, with no individual prescription. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn total_hold_seconds(holds: f64, seconds_each: f64) -> f64 {`
- `pub fn range_of_motion(start_deg: f64, end_deg: f64) -> f64 {`
- `pub fn flexibility_gain_percent(before: f64, after: f64) -> f64 fails { Error } {`
- `pub fn weekly_stretch_minutes(sessions: f64, minutes_each: f64) -> f64 {`
- `pub fn side_difference(left_deg: f64, right_deg: f64) -> f64 {`
- `pub fn average_hold(values: [f64]) -> f64 fails { Error } {`

## Example
```blood
assert salud_estiramientos.total_hold_seconds(4.0, 30.0) == 120.0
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
