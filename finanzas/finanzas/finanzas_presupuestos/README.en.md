# finanzas_presupuestos — Budgets

## Purpose
Budget variance, utilization, remaining amount, weighted allocation and savings rate. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `variance(actual: f64, budget: f64) -> f64`
- `variance_percent(actual: f64, budget: f64) -> f64 fails { Error }`
- `utilization(spent: f64, budget: f64) -> f64 fails { Error }`
- `remaining(spent: f64, budget: f64) -> f64`
- `allocate(total: f64, weights: [f64]) -> Vec<f64> fails { Error }`
- `savings_rate(income: f64, expenses: f64) -> f64 fails { Error }`

## Example
```blood
assert close(variance(1100000.0, 1000000.0), 100000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_presupuestos.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
