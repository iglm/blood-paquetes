# transporte_barcos — Boats

## Purpose
Exact knots and nautical miles (1 knot = 1.852 km/h), crossing time and generic ferry fare. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn knots_to_kmh(knots: f64) -> f64 {`
- `pub fn kmh_to_knots(speed_kmh: f64) -> f64 {`
- `pub fn crossing_hours(distance_nmi: f64, speed_knots: f64) -> f64 {`
- `pub fn ferry_fare_total(passengers: f64, fare_each: f64, vehicle_fee: f64) -> f64 {`
- `pub fn distance_in_hours(speed_knots: f64, hours: f64) -> f64 {`
- `pub fn fuel_per_nmi(liters: f64, distance_nmi: f64) -> f64 {`

## Example
```blood
assert transporte_barcos.knots_to_kmh(10.0) == 18.52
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
