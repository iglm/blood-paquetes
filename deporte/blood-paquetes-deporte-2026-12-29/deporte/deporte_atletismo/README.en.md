# deporte_atletismo — Athletics: marks

## Purpose
Generic athletics accounts: pace per kilometre, speed, mark improvement and margin over the qualifying mark, which enters as a parameter. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn athletics_pace_min_per_km(minutes: f64, km: f64) -> f64 {`
- `pub fn speed_m_per_s(meters: f64, seconds: f64) -> f64 {`
- `pub fn mark_improvement_seconds(old_mark: f64, new_mark: f64) -> f64 {`
- `pub fn improvement_percent(old_mark: f64, new_mark: f64) -> f64 {`
- `pub fn split_seconds(total_seconds: f64, splits: f64) -> f64 {`
- `pub fn qualifying_margin_seconds(standard: f64, mark: f64) -> f64 {`

## Example
```blood
assert deporte_atletismo.athletics_pace_min_per_km(40.0, 10.0) == 4.0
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
