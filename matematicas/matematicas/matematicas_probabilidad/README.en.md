# matematicas_probabilidad — Probability

## Purpose
Simple probability, complement, union, independence, conditional probability, Bayes' theorem, expected value and odds, with validated denominators. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `simple(favorable: u64, total: u64) -> f64 fails { Error } {`
- `complement(p: f64) -> f64 {`
- `union(p_a: f64, p_b: f64, p_both: f64) -> f64 {`
- `independent_both(p_a: f64, p_b: f64) -> f64 {`
- `conditional(p_both: f64, p_given: f64) -> f64 fails { Error } {`
- `bayes(prior: f64, likelihood: f64, evidence: f64) -> f64 fails { Error } {`
- `expected_value(values: [f64], probabilities: [f64]) -> f64 fails { Error } {`
- `odds(p: f64) -> f64 fails { Error } {`

## Example
```blood
assert matematicas_probabilidad.complement(0.25) == 0.75
```
The example is verified in `lib_tests.blood` against known numeric values.

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, mathematics and advanced statistics lane (wave 3) of `iglm/blood-paquetes`, pending cold verification by a distinct account and integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared above; no origin code was copied.
