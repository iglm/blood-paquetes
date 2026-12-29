# transporte_consumo — Fuel consumption

## Purpose
Consumption per 100 km, range, trip cost and emissions with factor as parameter (no official factor frozen). Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn liters_for_trip(distance_km: f64, liters_per_100km: f64) -> f64 {`
- `pub fn consumption_per_100km(liters: f64, distance_km: f64) -> f64 {`
- `pub fn km_per_liter(distance_km: f64, liters: f64) -> f64 {`
- `pub fn range_km(tank_liters: f64, liters_per_100km: f64) -> f64 {`
- `pub fn fuel_cost(distance_km: f64, liters_per_100km: f64, price_per_liter: f64) -> f64 {`
- `pub fn emissions_kg(liters: f64, kg_per_liter: f64) -> f64 {`

## Example
```blood
assert transporte_consumo.liters_for_trip(250.0, 8.0) == 20.0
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
