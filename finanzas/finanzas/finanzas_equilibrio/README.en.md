# finanzas_equilibrio — Break-even

## Purpose
Contribution margin, break-even units and revenue, profit and units for a target. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `contribution_margin(price: f64, variable_cost: f64) -> f64`
- `margin_ratio(price: f64, variable_cost: f64) -> f64 fails { Error }`
- `break_even_units(fixed_costs: f64, price: f64, variable_cost: f64) -> f64 fails { Error }`
- `break_even_revenue(fixed_costs: f64, price: f64, variable_cost: f64) -> f64 fails { Error }`
- `profit(units: f64, fixed_costs: f64, price: f64, variable_cost: f64) -> f64`
- `target_units(fixed_costs: f64, target_profit: f64, price: f64, variable_cost: f64) -> f64 fails { Error }`

## Example
```blood
assert close(contribution_margin(10000.0, 6000.0), 4000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_equilibrio.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
