# finanzas_balances — Balance sheets

## Purpose
Accounting equation, equity, working capital, current ratio, debt ratio, ROA and ROE. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `equity(assets: f64, liabilities: f64) -> f64`
- `balances(assets: f64, liabilities: f64, equity_value: f64) -> bool`
- `working_capital(current_assets: f64, current_liabilities: f64) -> f64`
- `current_ratio(current_assets: f64, current_liabilities: f64) -> f64 fails { Error }`
- `debt_ratio(liabilities: f64, assets: f64) -> f64 fails { Error }`
- `roa(net_income: f64, assets: f64) -> f64 fails { Error }`
- `roe(net_income: f64, equity_value: f64) -> f64 fails { Error }`

## Example
```blood
assert close(equity(10000000.0, 4000000.0), 6000000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_balances.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
