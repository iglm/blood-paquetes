# transporte_trenes — Trains

## Purpose
Generic rail fare, pass break-even point, average speed with stops and platform slack as parameter. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn rail_fare_total(passengers: f64, fare_each: f64) -> f64 {`
- `pub fn pass_break_even_trips(pass_price: f64, fare_each: f64) -> f64 {`
- `pub fn average_speed_with_stops(distance_km: f64, moving_hours: f64, stop_hours: f64) -> f64 {`
- `pub fn platform_slack_minutes(arrival_minute: f64, departure_minute: f64, transfer_minutes: f64) -> f64 {`
- `pub fn fare_per_km_rail(fare: f64, distance_km: f64) -> f64 {`
- `pub fn pass_savings(trips: f64, fare_each: f64, pass_price: f64) -> f64 {`

## Example
```blood
assert transporte_trenes.rail_fare_total(2.0, 80000.0) == 160000.0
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
