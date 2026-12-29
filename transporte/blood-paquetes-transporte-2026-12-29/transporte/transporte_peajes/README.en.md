# transporte_peajes — Tolls

## Purpose
Toll totals with fares as parameters: round trip, cost per km, split among occupants and discount. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn total_tolls(count: f64, price_each: f64) -> f64 {`
- `pub fn round_trip_tolls(count: f64, price_each: f64) -> f64 {`
- `pub fn toll_cost_per_km(total: f64, distance_km: f64) -> f64 {`
- `pub fn toll_share_per_person(total: f64, people: f64) -> f64 {`
- `pub fn tolls_with_discount(total: f64, discount_ratio: f64) -> f64 {`
- `pub fn tolls_share_of_trip(tolls: f64, trip_total: f64) -> f64 {`

## Example
```blood
assert transporte_peajes.total_tolls(5.0, 12000.0) == 60000.0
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
