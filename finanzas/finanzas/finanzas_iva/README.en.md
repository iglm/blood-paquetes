# finanzas_iva — Colombia VAT

## Purpose
VAT with the rate as a parameter and Colombia's general 19% rate (Tax Statute art. 468). It does not decide whether an item is taxed, exempt or excluded. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `general_rate() -> f64`
- `vat_amount(base: f64, rate: f64) -> f64`
- `total_with_vat(base: f64, rate: f64) -> f64`
- `base_from_total(total: f64, rate: f64) -> f64 fails { Error }`
- `vat_from_total(total: f64, rate: f64) -> f64 fails { Error }`
- `net_vat_payable(generated: f64, deductible: f64) -> f64`

## Example
```blood
assert close(general_rate(), 0.19)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_iva.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
