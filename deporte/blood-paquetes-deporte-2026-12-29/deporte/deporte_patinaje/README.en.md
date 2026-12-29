# deporte_patinaje — Speed skating

## Purpose
Generic speed-skating accounts: lap speed, laps per distance, gap in metres and finish margin. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn lap_speed_kmh(lap_meters: f64, lap_seconds: f64) -> f64 {`
- `pub fn laps_for_distance(total_meters: f64, lap_meters: f64) -> f64 {`
- `pub fn race_seconds_from_laps(laps: f64, lap_seconds: f64) -> f64 {`
- `pub fn gap_meters(speed_m_per_s: f64, gap_seconds: f64) -> f64 {`
- `pub fn average_lap_seconds(total_seconds: f64, laps: f64) -> f64 {`
- `pub fn finish_margin_seconds(second_time: f64, winner_time: f64) -> f64 {`

## Example
```blood
assert deporte_patinaje.lap_speed_kmh(400.0, 40.0) == 36.0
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
