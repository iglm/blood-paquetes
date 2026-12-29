# transporte_velocidad — Average speed

## Purpose
Average speed, travel time and km/h, m/s and mph conversions (exact mile 1.609344 km). Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn average_speed_kmh(distance_km: f64, hours: f64) -> f64 {`
- `pub fn travel_hours(distance_km: f64, speed_kmh: f64) -> f64 {`
- `pub fn distance_at_speed_km(speed_kmh: f64, hours: f64) -> f64 {`
- `pub fn kmh_to_ms(speed_kmh: f64) -> f64 {`
- `pub fn ms_to_kmh(speed_ms: f64) -> f64 {`
- `pub fn kmh_to_mph(speed_kmh: f64) -> f64 {`
- `pub fn pace_min_per_km(speed_kmh: f64) -> f64 {`

## Example
```blood
assert transporte_velocidad.average_speed_kmh(240.0, 3.0) == 80.0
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
