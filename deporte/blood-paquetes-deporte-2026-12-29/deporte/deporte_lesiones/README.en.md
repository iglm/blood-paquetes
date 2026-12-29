# deporte_lesiones — Injuries: prevention structure

## Purpose
Generic load-and-rest prevention structure: load spikes, acute/chronic ratio and rest days. Does not diagnose and is not medical advice. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn load_spike_ratio(this_week_load: f64, last_week_load: f64) -> f64 {`
- `pub fn acute_chronic_ratio(acute_load: f64, chronic_load: f64) -> f64 {`
- `pub fn rest_day_ratio(rest_days: f64, total_days: f64) -> f64 {`
- `pub fn progression_percent(old_load: f64, new_load: f64) -> f64 {`
- `pub fn days_between_sessions(sessions_per_week: f64) -> f64 {`
- `pub fn within_load_cap(planned_load: f64, cap_load: f64) -> bool {`

## Example
```blood
assert deporte_lesiones.load_spike_ratio(110.0, 100.0) == 1.1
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
