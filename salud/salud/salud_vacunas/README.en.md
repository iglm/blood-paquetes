# salud_vacunas — Vaccines, schedule structure

## Purpose
Generic schedule structure: remaining doses, population coverage, minimum interval as a parameter, next due day and schedule completion percentage. Contains no country's calendar and does not recommend for or against vaccination; verify with the health authority. Original house code. Reference: Generic arithmetic structure; intervals and doses are parameters, with no official calendar frozen in. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn doses_remaining(required: f64, received: f64) -> f64 {`
- `pub fn coverage_percent(vaccinated: f64, population: f64) -> f64 fails { Error } {`
- `pub fn interval_ok(days_since_last: f64, minimum_interval_days: f64) -> bool {`
- `pub fn next_due_day(start_day: f64, interval_days: f64) -> f64 {`
- `pub fn completion_percent(received: f64, required: f64) -> f64 fails { Error } {`
- `pub fn overdue_days(today: f64, due_day: f64) -> f64 {`

## Example
```blood
assert salud_vacunas.coverage_percent(900.0, 1000.0)? == 90.0
```
The example is verified in `lib_tests.blood` with known numeric values.

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, health and body lane (wave 4) of `iglm/blood-paquetes`, pending cold verification by a distinct account and integration by Muse 1. Own code license: MIT (repository LICENSE). Source and reference license declared above; no source code copied.
