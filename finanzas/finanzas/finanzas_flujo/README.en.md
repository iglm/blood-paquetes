# finanzas_flujo — Cash flow

## Purpose
Net flow, cumulative flow, ending balance, average, net present value and simple payback period. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `net_flow(inflows: [f64], outflows: [f64]) -> f64`
- `cumulative(flows: [f64]) -> Vec<f64>`
- `ending_balance(opening: f64, flows: [f64]) -> f64`
- `average_flow(flows: [f64]) -> f64 fails { Error }`
- `npv(rate: f64, flows: [f64]) -> f64`
- `payback_period(initial: f64, flows: [f64]) -> Option<u64>`

## Example
```blood
assert close(net_flow([100.0, 200.0], [50.0]), 250.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_flujo.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
