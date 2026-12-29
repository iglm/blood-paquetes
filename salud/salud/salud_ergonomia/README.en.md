# salud_ergonomia — Ergonomics

## Purpose
Educational 20-20-20 rule (breaks every 20 minutes), screen offset from eye height, lifting index load/recommended as a parameter and repetitive cycles. Does not certify workstations. Original house code. Reference: 20-20-20 rule as general educational reference; other arithmetic parameterized. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn eye_breaks(work_minutes: f64) -> f64 {`
- `pub fn screen_offset_cm(eye_height_cm: f64, screen_center_cm: f64) -> f64 {`
- `pub fn lifting_index(load_kg: f64, recommended_kg: f64) -> f64 fails { Error } {`
- `pub fn repetitive_cycles(per_minute: f64, minutes: f64) -> f64 {`
- `pub fn desk_elbow_difference_cm(desk_cm: f64, elbow_cm: f64) -> f64 {`
- `pub fn break_share_percent(break_minutes: f64, total_minutes: f64) -> f64 fails { Error } {`

## Example
```blood
assert salud_ergonomia.eye_breaks(240.0) == 12.0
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
