# deporte_entrenamiento — Training: sets

## Purpose
Generic set structure: load volume, total repetitions, rests between sets and weekly progression. No individual advice. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn series_volume_load(sets: f64, reps: f64, load_kg: f64) -> f64 {`
- `pub fn total_repetitions(sets: f64, reps: f64) -> f64 {`
- `pub fn rest_between_sets_seconds(sets: f64, rest_seconds: f64) -> f64 {`
- `pub fn session_total_minutes(work_minutes: f64, rest_minutes: f64) -> f64 {`
- `pub fn load_progression_percent(old_load: f64, new_load: f64) -> f64 {`
- `pub fn weekly_series_volume(session_volume: f64, sessions: f64) -> f64 {`

## Example
```blood
assert deporte_entrenamiento.series_volume_load(4.0, 8.0, 60.0) == 1920.0
```
The example is verified in `lib_tests.blood` with known numeric values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, sports lane (wave 6) of `iglm/blood-paquetes`, cold-verified by a distinct account, pending only integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no origin code was copied.
