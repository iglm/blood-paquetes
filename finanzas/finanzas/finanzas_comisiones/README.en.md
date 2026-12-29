# finanzas_comisiones — Commissions

## Purpose
Flat commission, tiered commission, net sales after commission, effective rate and target bonus. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `commission(sales: f64, rate: f64) -> f64`
- `tiered_commission(sales: f64, threshold: f64, low_rate: f64, high_rate: f64) -> f64`
- `net_after_commission(sales: f64, rate: f64) -> f64`
- `effective_rate(sales: f64, commission_value: f64) -> f64 fails { Error }`
- `target_bonus(sales: f64, target: f64, bonus: f64) -> f64`

## Example
```blood
assert close(commission(10000000.0, 0.05), 500000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_comisiones.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
