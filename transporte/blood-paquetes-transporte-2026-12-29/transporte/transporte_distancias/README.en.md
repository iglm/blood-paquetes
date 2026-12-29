# transporte_distancias — Distances

## Purpose
Exact distance conversions (statute mile 1.609344 km and nautical mile 1.852 km, exact definitions) and route distance by segments with detour factor. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn km_to_miles(km: f64) -> f64 {`
- `pub fn miles_to_km(miles: f64) -> f64 {`
- `pub fn km_to_nautical_miles(km: f64) -> f64 {`
- `pub fn nautical_miles_to_km(nmi: f64) -> f64 {`
- `pub fn route_distance_km(a: f64, b: f64, c: f64) -> f64 {`
- `pub fn detour_ratio(route_km: f64, straight_km: f64) -> f64 {`

## Example
```blood
assert transporte_distancias.km_to_miles(1.609344) == 1.0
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
