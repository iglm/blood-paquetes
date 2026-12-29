# finanzas_recibos — Receipts and payments

## Purpose
Receipt total, tip, change, splitting among people, balance after a payment and full payment check. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `receipt_total(amounts: [f64]) -> f64`
- `tip_amount(total: f64, rate: f64) -> f64`
- `total_with_tip(total: f64, rate: f64) -> f64`
- `change_due(paid: f64, total: f64) -> f64`
- `split_bill(total: f64, people: u64) -> f64 fails { Error }`
- `balance_after_payment(total: f64, payments: [f64]) -> f64`
- `is_fully_paid(total: f64, payments: [f64]) -> bool`

## Example
```blood
assert close(receipt_total([10000.0, 20000.0, 5000.0]), 35000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_recibos.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
