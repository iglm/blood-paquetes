# matematicas_regla_tres — Rule of three

## Purpose
Direct, inverse and compound rule of three, and proportional sharing of a total among parts. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `direct(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `inverse(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `compound_direct(a1: f64, b1: f64, a2: f64, b2: f64, c: f64) -> f64 fails { Error } {`
- `share(total: f64, part: f64, total_parts: f64) -> f64 fails { Error } {`

## Example
```blood
assert matematicas_regla_tres.direct(4.0, 10.0, 6.0)? == 15.0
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
