# transporte_bicicletas — Bicycles

## Purpose
Gear ratio, development per pedal stroke and speed from cadence with wheel circumference as parameter. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn gear_ratio(chainring_teeth: f64, cog_teeth: f64) -> f64 {`
- `pub fn development_meters(ratio: f64, wheel_circumference_m: f64) -> f64 {`
- `pub fn speed_kmh_at_cadence(development_m: f64, cadence_rpm: f64) -> f64 {`
- `pub fn cadence_for_speed(speed_kmh: f64, development_m: f64) -> f64 {`
- `pub fn ride_hours(distance_km: f64, speed_kmh: f64) -> f64 {`
- `pub fn energy_kcal(hours: f64, kcal_per_hour: f64) -> f64 {`

## Example
```blood
assert transporte_bicicletas.gear_ratio(44.0, 11.0) == 4.0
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
