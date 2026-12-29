# deporte_records — Records: structure

## Purpose
Generic record structure: margin, percentage, age, attempts remaining and beating a time or distance record. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn record_margin(old_record: f64, new_record: f64) -> f64 {`
- `pub fn record_percent_change(old_record: f64, new_record: f64) -> f64 {`
- `pub fn record_age_years(current_year: f64, set_year: f64) -> f64 {`
- `pub fn attempts_remaining(max_attempts: f64, used_attempts: f64) -> f64 {`
- `pub fn beats_time_record(new_time: f64, record_time: f64) -> bool {`
- `pub fn beats_distance_record(new_distance: f64, record_distance: f64) -> bool {`

## Example
```blood
assert deporte_records.record_margin(10.0, 9.8) == 0.1999999999999993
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
