# matematicas_porcentajes — Compound percentages

## Purpose
Successive percentage changes that compound by multiplying factors, not by adding rates, with recovery of the original value and the equivalent total rate. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `apply_change(value: f64, rate: f64) -> f64 {`
- `apply_changes(value: f64, rates: [f64]) -> f64 {`
- `total_rate(rates: [f64]) -> f64 {`
- `recover_original(final_value: f64, rate: f64) -> f64 fails { Error } {`
- `percent_of(part: f64, whole: f64) -> f64 fails { Error } {`
- `change_rate(old_value: f64, new_value: f64) -> f64 fails { Error } {`

## Example
```blood
assert matematicas_porcentajes.apply_changes(100.0, [0.10, 0.10]) > 120.0
```
The example is verified in `lib_tests.blood` against known numeric values.

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, mathematics and advanced statistics lane (wave 3) of `iglm/blood-paquetes`, pending cold verification by a distinct account and integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared above; no origin code was copied.
