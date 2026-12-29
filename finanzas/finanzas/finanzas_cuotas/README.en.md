# finanzas_cuotas — Loan installments

## Purpose
Fixed installment (French system), total paid, total interest and balance after k payments. Rate per period as a fraction. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `monthly_payment(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `total_paid(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `total_interest(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `remaining_balance(principal: f64, rate: f64, payments: u64, paid: u64) -> f64 fails { Error }`

## Example
```blood
assert close(monthly_payment(1200000.0, 0.0, 12)?, 100000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_cuotas.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
