# salud_frecuencia_cardiaca — Heart rate zones

## Purpose
Estimated maximum heart rate (220−age and Tanaka 208−0.7·age), educational zones 1–5 by percentage, Karvonen method and recovery drop. Population estimates. Original house code. Reference: Published 220−age and Tanaka equations; generic percentage zones declared. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn hr_max_220(age_years: f64) -> f64 {`
- `pub fn hr_max_tanaka(age_years: f64) -> f64 {`
- `pub fn zone_low(hr_max: f64, zone: i64) -> f64 fails { Error } {`
- `pub fn zone_high(hr_max: f64, zone: i64) -> f64 fails { Error } {`
- `pub fn karvonen(resting_hr: f64, hr_max: f64, intensity_percent: f64) -> f64 {`
- `pub fn recovery_drop(peak_hr: f64, after_one_minute_hr: f64) -> f64 {`

## Example
```blood
assert salud_frecuencia_cardiaca.hr_max_220(40.0) == 180.0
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
