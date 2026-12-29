# salud_primeros_auxilios — First aid steps and timing

## Purpose
Educational timing and counts: reference compression rate 100–120 per minute, 30:2 cycles, body area by rule of nines as a sum of parts and percent of steps completed. Does not replace first-aid training or emergency care; in an emergency call the local number. Original house code. Reference: Rate 100–120/min and 30:2 ratio as general educational resuscitation reference; standard rule of nines. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn compression_rate_ok(per_minute: f64) -> bool {`
- `pub fn compressions_in(minutes: f64, per_minute: f64) -> f64 {`
- `pub fn cycles_30_2(compressions: f64) -> f64 {`
- `pub fn breaths_for_cycles(cycles: f64) -> f64 {`
- `pub fn rule_of_nines_percent(parts: [f64]) -> f64 fails { Error } {`
- `pub fn steps_completed_percent(done: f64, total_steps: f64) -> f64 fails { Error } {`

## Example
```blood
assert salud_primeros_auxilios.compression_rate_ok(110.0)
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
