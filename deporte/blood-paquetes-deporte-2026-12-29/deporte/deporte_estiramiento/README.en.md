# deporte_estiramiento — Sports stretching

## Purpose
Generic stretching structure: total holds, both sides, reach gain and weekly minutes. No individual advice. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn hold_total_seconds(holds: f64, seconds_each: f64) -> f64 {`
- `pub fn both_sides_seconds(per_side_seconds: f64) -> f64 {`
- `pub fn stretch_session_minutes(total_seconds: f64) -> f64 {`
- `pub fn reach_gain_cm(new_reach: f64, old_reach: f64) -> f64 {`
- `pub fn sport_weekly_stretch_minutes(session_minutes: f64, days: f64) -> f64 {`
- `pub fn hold_share_of_session(hold_seconds: f64, session_seconds: f64) -> f64 {`

## Example
```blood
assert deporte_estiramiento.hold_total_seconds(6.0, 30.0) == 180.0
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
