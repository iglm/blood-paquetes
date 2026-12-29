# transporte_llantas — Tires

## Purpose
Overall diameter from rim, width and aspect ratio (exact inch 25.4 mm), circumference, revolutions per km and psi/bar pressure (1 bar = 14.5037738 psi). Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn sidewall_mm(width_mm: f64, aspect_ratio: f64) -> f64 {`
- `pub fn overall_diameter_mm(rim_inches: f64, width_mm: f64, aspect_ratio: f64) -> f64 {`
- `pub fn circumference_m(diameter_mm: f64) -> f64 {`
- `pub fn revolutions_per_km(diameter_mm: f64) -> f64 {`
- `pub fn diameter_change_ratio(new_mm: f64, old_mm: f64) -> f64 {`
- `pub fn psi_to_bar(psi: f64) -> f64 {`
- `pub fn bar_to_psi(bar: f64) -> f64 {`

## Example
```blood
assert transporte_llantas.sidewall_mm(205.0, 55.0) == 112.75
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
