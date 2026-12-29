# finanzas_retenciones — Withholdings

## Purpose
Withholding tax with base and rate as parameters: the caller supplies the current rate from the DIAN table for the concept. Net, gross from net and total of several withholdings. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `withholding(base: f64, rate: f64) -> f64`
- `net_after_withholding(base: f64, rate: f64) -> f64`
- `gross_from_net(net: f64, rate: f64) -> f64 fails { Error }`
- `total_withholdings(bases: [f64], rates: [f64]) -> f64 fails { Error }`
- `effective_rate(base: f64, withheld: f64) -> f64 fails { Error }`

## Example
```blood
assert close(withholding(1000000.0, 0.025), 25000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_retenciones.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
