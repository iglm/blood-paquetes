# deporte_natacion — Swimming

## Purpose
Generic swimming accounts: pace per hundred metres, lengths, strokes and turns. Pool length enters as a parameter. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn pace_per_100m_seconds(seconds: f64, meters: f64) -> f64 {`
- `pub fn pool_lengths(total_meters: f64, pool_meters: f64) -> f64 {`
- `pub fn stroke_rate_per_minute(strokes: f64, minutes: f64) -> f64 {`
- `pub fn meters_per_stroke(meters: f64, strokes: f64) -> f64 {`
- `pub fn turn_count(lengths: f64) -> f64 {`
- `pub fn lap_split_seconds(total_seconds: f64, laps: f64) -> f64 {`

## Example
```blood
assert deporte_natacion.pace_per_100m_seconds(120.0, 200.0) == 60.0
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
