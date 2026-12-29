# finanzas_interes — Simple and compound interest

## Purpose
Simple interest, compound interest over whole periods, effective annual rate and the rule of 72. Rates as fractions (0.12 = 12%). Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `simple_interest(principal: f64, rate: f64, periods: f64) -> f64`
- `simple_amount(principal: f64, rate: f64, periods: f64) -> f64`
- `compound_amount(principal: f64, rate: f64, periods: u64) -> f64`
- `compound_interest(principal: f64, rate: f64, periods: u64) -> f64`
- `effective_annual_rate(nominal: f64, periods_per_year: u64) -> f64 fails { Error }`
- `rule_of_72(rate: f64) -> f64 fails { Error }`

## Example
```blood
assert close(simple_interest(1000000.0, 0.12, 2.0), 240000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_interes.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
