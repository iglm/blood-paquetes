# datos_vectores — Numeric vectors

## Purpose
Numeric vectors of any length: addition, subtraction, scaling, dot product, norm, normalization, distance and cosine similarity. Original code; method reference: NumPy operations (BSD-3-Clause licence), with no code copied. Blood already ships the official `math` package for 2D/3D vectors and matrices; this is the lane's any-length tabular minimum.

## Functions
- `add(a, b) -> Vec<f64> fails { Error }`
- `dot(a, b) -> f64 fails { Error }`
- `norm(a) -> f64`
- `normalize(a) -> Vec<f64> fails { Error }`
- `cosine_similarity(a, b) -> f64 fails { Error }`
- `subtract(a, b) -> Vec<f64> fails { Error }`
- `scale(a, factor) -> Vec<f64>`
- `distance(a, b) -> f64 fails { Error }`

## Example
```blood
assert datos_vectores.dot([1.0, 2.0], [3.0, 4.0])? == 11.0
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
