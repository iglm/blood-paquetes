# finanzas_prestaciones — Colombia social benefits

## Purpose
Severance (base × days/360), severance interest at 12% yearly pro-rated, service bonus and vacation pay (salary × days/720), per Labor Code formulas. Base includes transport allowance when applicable; the caller composes it. Not labor advice. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `severance(base: f64, days: f64) -> f64`
- `severance_interest(severance_value: f64, days: f64) -> f64`
- `service_bonus(base: f64, days: f64) -> f64`
- `vacation_pay(salary: f64, days: f64) -> f64`
- `total_benefits(base: f64, salary: f64, days: f64) -> f64`

## Example
```blood
assert close(severance(1800000.0, 360.0), 1800000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_prestaciones.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
