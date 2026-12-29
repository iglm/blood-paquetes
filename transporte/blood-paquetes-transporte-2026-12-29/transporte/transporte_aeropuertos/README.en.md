# transporte_aeropuertos — Airports and codes

## Purpose
Three-letter code structure via ASCII codes (A=65 to Z=90), timezone difference and generic deadlines as parameters; no airport directory. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn is_uppercase_letter(code: f64) -> bool {`
- `pub fn is_three_letter_code(a: f64, b: f64, c: f64) -> bool {`
- `pub fn code_checksum(a: f64, b: f64, c: f64) -> f64 {`
- `pub fn timezone_diff_hours(offset_a: f64, offset_b: f64) -> f64 {`
- `pub fn arrival_local_hour(departure_hour: f64, flight_hours: f64, tz_diff: f64) -> f64 {`
- `pub fn checkin_deadline_minutes(departure_minute: f64, minutes_before: f64) -> f64 {`

## Example
```blood
assert transporte_aeropuertos.is_uppercase_letter(65.0) == true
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
