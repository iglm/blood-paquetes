# matematicas_distribuciones — Probability distributions

## Purpose
Binomial, Poisson, normal, uniform and geometric distributions with mass or density functions and cumulative where applicable, declaring the normal cumulative approximation. Original house code. Method reference: Python `statistics` module (PSF License v2) and SciPy distributions (BSD-3-Clause), no code copied; the normal cumulative uses the classic Abramowitz and Stegun approximation declared in the code.

## Functions
- `binomial_pmf(n: u64, k: u64, p: f64) -> f64 fails { Error } {`
- `binomial_cdf(n: u64, k: u64, p: f64) -> f64 fails { Error } {`
- `poisson_pmf(lambda: f64, k: u64) -> f64 fails { Error } {`
- `normal_pdf(x: f64, mean: f64, sigma: f64) -> f64 fails { Error } {`
- `normal_cdf(x: f64, mean: f64, sigma: f64) -> f64 fails { Error } {`
- `uniform_mean(a: f64, b: f64) -> f64 {`
- `uniform_variance(a: f64, b: f64) -> f64 {`
- `geometric_pmf(p: f64, k: u64) -> f64 fails { Error } {`

## Example
```blood
assert matematicas_distribuciones.binomial_pmf(10, 5, 0.5)? > 0.24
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
