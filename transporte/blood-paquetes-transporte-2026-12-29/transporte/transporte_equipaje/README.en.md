# transporte_equipaje — Luggage

## Purpose
Total weight, excess over a limit as parameter, volume from dimensions and pieces needed; no airline rules frozen. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn total_weight_kg(a: f64, b: f64, c: f64) -> f64 {`
- `pub fn excess_kg(weight_kg: f64, limit_kg: f64) -> f64 {`
- `pub fn excess_fee(excess: f64, fee_per_kg: f64) -> f64 {`
- `pub fn volume_liters(length_cm: f64, width_cm: f64, height_cm: f64) -> f64 {`
- `pub fn fits_weight_limit(weight_kg: f64, limit_kg: f64) -> bool {`
- `pub fn linear_cm(length_cm: f64, width_cm: f64, height_cm: f64) -> f64 {`

## Example
```blood
assert transporte_equipaje.total_weight_kg(10.0, 8.0, 5.0) == 23.0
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
