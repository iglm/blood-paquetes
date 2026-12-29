# transporte_itinerarios — Itineraries

## Purpose
Generic itinerary structure: days, nights, slack and activity fit, with no real bookings or personal data. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn trip_days(start_day: f64, end_day: f64) -> f64 {`
- `pub fn trip_nights(days: f64) -> f64 {`
- `pub fn slack_minutes(available: f64, planned: f64) -> f64 {`
- `pub fn buffer_ratio(slack: f64, planned: f64) -> f64 {`
- `pub fn activities_fit(planned_minutes: f64, available_minutes: f64) -> bool {`
- `pub fn minutes_per_activity(total_minutes: f64, activities: f64) -> f64 {`

## Example
```blood
assert transporte_itinerarios.trip_days(10.0, 14.0) == 5.0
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
