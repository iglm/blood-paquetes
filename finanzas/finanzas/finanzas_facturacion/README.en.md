# finanzas_facturacion — Invoicing

## Purpose
Line total with discount, subtotal, invoice total with VAT and withholding, and balance due. It does not issue electronic invoices or validate with DIAN. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `line_total(quantity: f64, unit_price: f64, discount_rate: f64) -> f64`
- `subtotal(lines: [f64]) -> f64`
- `invoice_total(subtotal_value: f64, vat_rate: f64, withholding_rate: f64) -> f64`
- `balance_due(total: f64, paid: f64) -> f64`
- `is_paid(total: f64, paid: f64) -> bool`

## Example
```blood
assert close(line_total(10.0, 5000.0, 0.10), 45000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_facturacion.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
