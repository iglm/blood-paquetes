# finanzas_nomina — Basic payroll

## Purpose
Daily and hourly wage, gross with overtime, deductions with rates as parameters, net pay and employer cost. Health and pension rates are supplied by the caller under current rules. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `daily_wage(monthly_salary: f64) -> f64`
- `hourly_wage(monthly_salary: f64, monthly_hours: f64) -> f64 fails { Error }`
- `gross_pay(monthly_salary: f64, overtime_hours: f64, overtime_rate: f64) -> f64`
- `deductions(base: f64, health_rate: f64, pension_rate: f64) -> f64`
- `net_pay(gross: f64, health_rate: f64, pension_rate: f64, other: f64) -> f64`
- `employer_cost(salary: f64, burden_rate: f64) -> f64`

## Example
```blood
assert close(daily_wage(1800000.0), 60000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_nomina.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
