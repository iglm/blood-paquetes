# finanzas_suscripciones — Subscriptions

## Purpose
Monthly equivalent, annual cost with discount, proration, churn, MRR, ARR and simple lifetime value. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `monthly_equivalent(annual_price: f64) -> f64`
- `annual_cost(monthly_price: f64, discount_rate: f64) -> f64`
- `prorated(monthly_price: f64, days_used: f64, days_in_period: f64) -> f64 fails { Error }`
- `churn_rate(lost: f64, starting: f64) -> f64 fails { Error }`
- `mrr(subscribers: f64, monthly_price: f64) -> f64`
- `arr(monthly_recurring: f64) -> f64`
- `lifetime_value(monthly_margin: f64, churn: f64) -> f64 fails { Error }`

## Example
```blood
assert close(monthly_equivalent(120000.0), 10000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_suscripciones.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
