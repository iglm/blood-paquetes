# matematicas_fracciones — Exact fractions

## Purpose
Exact rational fractions with integer numerator and denominator, reduced by greatest common divisor with the sign normalized into the numerator, for accounts that must not go through decimals. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `make(numerator: i64, denominator: i64) -> Fraction fails { Error } {`
- `add(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `subtract(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `multiply(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `divide(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `to_f64(a: Fraction) -> f64 {`
- `equals(a: Fraction, b: Fraction) -> bool {`
- `compare(a: Fraction, b: Fraction) -> i64 {`

## Example
```blood
let sum = matematicas_fracciones.add(matematicas_fracciones.make(1, 2)?, matematicas_fracciones.make(1, 3)?)?
assert sum.numerator == 5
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
