# finanzas_divisas — Currencies

## Purpose
Conversion with the rate as a parameter, inverse rate, cross rate, bid-ask spread and conversion with a fee. It carries no market rates. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `convert(amount: f64, rate: f64) -> f64`
- `inverse_rate(rate: f64) -> f64 fails { Error }`
- `cross_rate(rate_a: f64, rate_b: f64) -> f64 fails { Error }`
- `spread_percent(buy: f64, sell: f64) -> f64 fails { Error }`
- `convert_with_fee(amount: f64, rate: f64, fee_rate: f64) -> f64`

## Example
```blood
assert close(convert(100.0, 4000.0), 400000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_divisas.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
