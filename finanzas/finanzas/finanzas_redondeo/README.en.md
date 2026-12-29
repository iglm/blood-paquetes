# finanzas_redondeo — Money rounding

## Purpose
Rounding to cents and to n decimals (half up in absolute value), floor, ceiling and rounding to the nearest multiple, useful for cash. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `round_to(value: f64, decimals: u64) -> f64`
- `round_money(value: f64) -> f64`
- `floor_money(value: f64) -> f64`
- `ceil_money(value: f64) -> f64`
- `round_to_nearest(value: f64, step: f64) -> f64 fails { Error }`

## Example
```blood
assert close(round_money(1234.567), 1234.57)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_redondeo.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
