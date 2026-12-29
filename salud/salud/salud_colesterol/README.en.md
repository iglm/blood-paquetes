# salud_colesterol — Cholesterol reference ranges

## Purpose
Educational reference codes for adult total cholesterol, LDL, HDL and triglycerides, non-HDL cholesterol, Friedewald-estimated LDL and total/HDL ratio. A single panel does not diagnose or decide treatment. The Friedewald estimate loses validity with high triglycerides. Original house code. Reference: Adult desirable levels total <200, LDL <100, HDL ≥60, triglycerides <150 mg/dL, Illinois Department of Public Health reference verified 2026-12-29 at https://dph.illinois.gov/topics-services/diseases-and-conditions/heart-stroke/know-your-numbers.html No code copied from the source.

Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional.

## Functions
- `pub fn total_category_code(mg_dl: f64) -> i64 {`
- `pub fn ldl_category_code(mg_dl: f64) -> i64 {`
- `pub fn hdl_category_code(mg_dl: f64) -> i64 {`
- `pub fn triglycerides_category_code(mg_dl: f64) -> i64 {`
- `pub fn non_hdl(total: f64, hdl: f64) -> f64 {`
- `pub fn friedewald_ldl(total: f64, hdl: f64, triglycerides: f64) -> f64 {`
- `pub fn total_hdl_ratio(total: f64, hdl: f64) -> f64 fails { Error } {`

## Example
```blood
assert salud_colesterol.total_category_code(180.0) == 0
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
