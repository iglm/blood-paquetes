# transporte_visas — Visas (structure)

## Purpose
Generic stay structure with limits as parameters (allowed days, window, entries); no country rules frozen and no personal data. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn stay_days(entry_day: f64, exit_day: f64) -> f64 {`
- `pub fn days_left(allowed_days: f64, used_days: f64) -> f64 {`
- `pub fn overstay_days(used_days: f64, allowed_days: f64) -> f64 {`
- `pub fn entries_remaining(allowed_entries: f64, used_entries: f64) -> f64 {`
- `pub fn window_used_ratio(used_days: f64, window_days: f64) -> f64 {`
- `pub fn within_limit(used_days: f64, allowed_days: f64) -> bool {`

## Example
```blood
assert transporte_visas.stay_days(100.0, 109.0) == 10.0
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
Produced by Muse 8, transport and travel lane (wave 5) of `iglm/blood-paquetes`, cold-verified by a distinct account, pending only integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no origin code was copied.
