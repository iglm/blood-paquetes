# transporte_pasaportes — Passports (structure)

## Purpose
Generic document-validity structure with days as day numbers: days remaining, month rule as parameter and pages; no personal data or country rules frozen. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn days_remaining(expiry_day: f64, today_day: f64) -> f64 {`
- `pub fn meets_validity_rule(expiry_day: f64, travel_day: f64, required_days: f64) -> bool {`
- `pub fn validity_used_ratio(issued_day: f64, today_day: f64, expiry_day: f64) -> f64 {`
- `pub fn pages_remaining(total_pages: f64, used_pages: f64) -> f64 {`
- `pub fn renew_by_day(expiry_day: f64, required_days: f64) -> f64 {`
- `pub fn is_expired(expiry_day: f64, today_day: f64) -> bool {`

## Example
```blood
assert transporte_pasaportes.days_remaining(1000.0, 800.0) == 200.0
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
