# datos_aleatorios — Seeded random and sampling

## Purpose
Deterministic seeded xorshift64 generator (same seed, same sequence), floats in [0,1), ranged integers, shuffling and sampling without replacement. Not cryptographic. Original code; behaviour reference: Python `random` module (PSF License v2), copying neither code nor algorithm. Blood ships `std.rand`; this package pins the sequence for reproducible lane tests.

## Functions
- `Rng.new(seed) -> Rng`
- `next_u64(mut rng) -> u64`
- `next_f64(mut rng) -> f64`
- `next_range(mut rng, lo, hi) -> i64 fails { Error }`
- `shuffle_numbers(xs, seed) -> Vec<f64>`
- `sample_numbers(xs, k, seed) -> Vec<f64> fails { Error }`
- `systematic_sample(xs, step, start) -> Vec<f64> fails { Error }`

## Example
```blood
let rng = datos_aleatorios.Rng.new(42)
let first = datos_aleatorios.next_f64(mut rng)
```
The example is verified in `lib_tests.blood` against known numeric values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, data and statistics lane of `iglm/blood-paquetes`, pending cold verification by a distinct account and integration by Muse 1. Own-code licence: MIT (repository LICENSE). Reference origin and licence declared above; no origin code was copied.
