# salud_sueno — Sleep cycles

## Purpose
Educational cycles of about 90 minutes, bedtime from wake time, sleep efficiency and accumulated debt. The 90-minute cycle is an educational average, not an individual rule. Original house code. Reference: Average 90-minute cycle declared a general educational approximation. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn cycles_in(minutes: f64) -> f64 {`
- `pub fn sleep_minutes(cycles: f64) -> f64 {`
- `pub fn bedtime_minute(wake_minute: f64, cycles: f64, latency_minutes: f64) -> f64 {`
- `pub fn efficiency_percent(asleep_minutes: f64, in_bed_minutes: f64) -> f64 fails { Error } {`
- `pub fn debt_minutes(target_minutes: f64, actual_minutes: f64, nights: f64) -> f64 {`
- `pub fn weekly_average_minutes(values: [f64]) -> f64 fails { Error } {`

## Example
```blood
assert salud_sueno.sleep_minutes(5.0) == 450.0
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
