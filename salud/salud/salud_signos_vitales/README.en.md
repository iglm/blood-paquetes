# salud_signos_vitales — Vital signs

## Purpose
Conversions and counts: respiratory rate and pulse from timed counts, temperature °C↔°F, educational saturation code (0 ≥95%; 1: 90–94%; 2 <90%) and fever code ≥38 °C. General reference; a single sign does not diagnose. Original house code. Reference: Exact conversions and generic educational thresholds declared as general reference. No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn respiratory_rate(breaths: f64, seconds: f64) -> f64 fails { Error } {`
- `pub fn pulse_rate(beats: f64, seconds: f64) -> f64 fails { Error } {`
- `pub fn celsius_to_fahrenheit(celsius: f64) -> f64 {`
- `pub fn fahrenheit_to_celsius(fahrenheit: f64) -> f64 {`
- `pub fn spo2_code(percent: f64) -> i64 {`
- `pub fn fever_code(celsius: f64) -> i64 {`

## Example
```blood
assert salud_signos_vitales.pulse_rate(18.0, 15.0)? == 72.0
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
