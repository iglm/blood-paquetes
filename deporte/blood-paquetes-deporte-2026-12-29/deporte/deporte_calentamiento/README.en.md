# deporte_calentamiento — Warm-up

## Purpose
Generic warm-up structure: share of the total, minutes per drill, intensity ramp per step and plan completion. No individual advice. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn warmup_share(warmup_minutes: f64, total_minutes: f64) -> f64 {`
- `pub fn drill_minutes_total(drills: f64, minutes_each: f64) -> f64 {`
- `pub fn ramp_increment(start_level: f64, end_level: f64, steps: f64) -> f64 {`
- `pub fn warmup_remaining_minutes(planned: f64, elapsed: f64) -> f64 {`
- `pub fn is_warmup_complete(elapsed: f64, planned: f64) -> bool {`
- `pub fn warmup_minutes_from_share(total_minutes: f64, share: f64) -> f64 {`

## Example
```blood
assert deporte_calentamiento.warmup_share(15.0, 60.0) == 0.25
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
