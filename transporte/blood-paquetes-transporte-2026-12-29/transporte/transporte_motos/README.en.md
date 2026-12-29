# transporte_motos — Motorcycles: maintenance

## Purpose
Maintenance intervals as parameters: km since service, km to next and cost per km; no manufacturer manual frozen. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn km_since_service(current_km: f64, last_service_km: f64) -> f64 {`
- `pub fn km_until_service(interval_km: f64, since_km: f64) -> f64 {`
- `pub fn service_due(since_km: f64, interval_km: f64) -> bool {`
- `pub fn maintenance_cost_per_km(service_cost: f64, interval_km: f64) -> f64 {`
- `pub fn services_per_year(km_per_year: f64, interval_km: f64) -> f64 {`
- `pub fn annual_maintenance_cost(km_per_year: f64, interval_km: f64, service_cost: f64) -> f64 {`

## Example
```blood
assert transporte_motos.km_since_service(15000.0, 12000.0) == 3000.0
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
