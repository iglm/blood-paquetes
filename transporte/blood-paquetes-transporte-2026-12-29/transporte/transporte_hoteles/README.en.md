# transporte_hoteles — Hotels and bookings (structure)

## Purpose
Generic stay structure: nights, taxes and cancellation as parameters; no real bookings or personal data. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn nights(checkin_day: f64, checkout_day: f64) -> f64 {`
- `pub fn stay_subtotal(nights_value: f64, price_per_night: f64) -> f64 {`
- `pub fn stay_total(subtotal: f64, tax_ratio: f64, fees: f64) -> f64 {`
- `pub fn per_person_per_night(total: f64, people: f64, nights_value: f64) -> f64 {`
- `pub fn cancellation_fee(total: f64, fee_ratio: f64) -> f64 {`
- `pub fn deposit_due(total: f64, deposit_ratio: f64) -> f64 {`

## Example
```blood
assert transporte_hoteles.nights(10.0, 14.0) == 4.0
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
