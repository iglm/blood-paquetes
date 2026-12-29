# finanzas_precios — Pricing with margin

## Purpose
Price from cost with margin on price or markup on cost, and margin and markup rates. Margin and markup differ and are not confused here. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `price_with_margin(cost: f64, margin_rate: f64) -> f64 fails { Error }`
- `price_with_markup(cost: f64, markup_rate: f64) -> f64`
- `margin_rate(price: f64, cost: f64) -> f64 fails { Error }`
- `markup_rate(price: f64, cost: f64) -> f64 fails { Error }`
- `minimum_price(cost: f64, minimum_margin: f64) -> f64 fails { Error }`

## Example
```blood
assert close(price_with_margin(6000.0, 0.40)?, 10000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_precios.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
