# finanzas_amortizacion — Amortization and depreciation

## Purpose
German amortization (constant principal), interest in a French installment and straight-line asset depreciation. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `german_principal(principal: f64, payments: u64) -> f64 fails { Error }`
- `german_payment(principal: f64, rate: f64, payments: u64, index: u64) -> f64 fails { Error }`
- `german_total_interest(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `straight_line_depreciation(cost: f64, salvage: f64, life_years: f64) -> f64 fails { Error }`
- `book_value(cost: f64, salvage: f64, life_years: f64, years: f64) -> f64 fails { Error }`

## Example
```blood
assert close(german_principal(1200000.0, 12)?, 100000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_amortizacion.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
