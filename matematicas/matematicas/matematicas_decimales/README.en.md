# matematicas_decimales — Repeating decimals and rounding

## Purpose
Exact conversion of repeating decimals to fractions, detection of terminating decimals from the denominator, and rounding or truncation to a number of places. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `fraction_from_repeating(nonrep: u64, nonrep_len: u64, rep: u64, rep_len: u64) -> DecimalFraction fails { Error } {`
- `value_from_repeating(nonrep: u64, nonrep_len: u64, rep: u64, rep_len: u64) -> f64 fails { Error } {`
- `is_terminating(denominator: u64) -> bool fails { Error } {`
- `round_to(value: f64, places: u64) -> f64 {`
- `trunc_to(value: f64, places: u64) -> f64 {`

## Example
```blood
let sixth = matematicas_decimales.fraction_from_repeating(1, 1, 6, 1)?
assert sixth.denominator == 6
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
