# transporte_vuelos — Flights and layovers

## Purpose
Flight times with layover, minimum connection as parameter and slack; no schedules or real bookings. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn total_travel_minutes(leg1: f64, layover: f64, leg2: f64) -> f64 {`
- `pub fn layover_minutes(arrival_minute: f64, departure_minute: f64) -> f64 {`
- `pub fn meets_min_connection(layover: f64, minimum: f64) -> bool {`
- `pub fn connection_slack(layover: f64, minimum: f64) -> f64 {`
- `pub fn flying_minutes(total: f64, layover: f64) -> f64 {`
- `pub fn layover_share(layover: f64, total: f64) -> f64 {`

## Example
```blood
assert transporte_vuelos.total_travel_minutes(120.0, 90.0, 180.0) == 390.0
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
