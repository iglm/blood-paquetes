# transporte_buses — Buses

## Purpose
Fare, occupancy, free seats and time with stops, all with generic parameters. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn fare_total(passengers: f64, fare_each: f64) -> f64 {`
- `pub fn occupancy_ratio(passengers: f64, seats: f64) -> f64 {`
- `pub fn seats_remaining(seats: f64, passengers: f64) -> f64 {`
- `pub fn trip_minutes(distance_km: f64, speed_kmh: f64, stops: f64, minutes_per_stop: f64) -> f64 {`
- `pub fn fare_per_km(fare: f64, distance_km: f64) -> f64 {`
- `pub fn group_discount_total(total: f64, discount_ratio: f64) -> f64 {`

## Example
```blood
assert transporte_buses.fare_total(4.0, 50000.0) == 200000.0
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
