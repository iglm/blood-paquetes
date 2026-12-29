# transporte_carros — Cars: maintenance

## Purpose
Next service, rotation and total cost per km with intervals and prices as parameters; no manufacturer manual frozen. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn next_service_km(last_service_km: f64, interval_km: f64) -> f64 {`
- `pub fn km_overdue(current_km: f64, due_km: f64) -> f64 {`
- `pub fn rotation_due(since_rotation_km: f64, interval_km: f64) -> bool {`
- `pub fn total_cost_per_km(fuel_per_km: f64, maintenance_per_km: f64, tires_per_km: f64) -> f64 {`
- `pub fn annual_running_cost(km_per_year: f64, cost_per_km_value: f64) -> f64 {`
- `pub fn service_budget_monthly(annual_cost: f64) -> f64 {`

## Example
```blood
assert transporte_carros.next_service_km(40000.0, 10000.0) == 50000.0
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
