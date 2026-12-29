# finanzas_descuentos — Discounts

## Purpose
Single and successive discounts, net price and implied discount rate. Rates as fractions. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `discount_amount(price: f64, rate: f64) -> f64`
- `net_price(price: f64, rate: f64) -> f64`
- `successive_discount(price: f64, rates: [f64]) -> f64`
- `implied_discount_rate(list_price: f64, net: f64) -> f64 fails { Error }`
- `combined_discount_rate(rates: [f64]) -> f64`

## Example
```blood
assert close(discount_amount(100000.0, 0.20), 20000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_descuentos.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
