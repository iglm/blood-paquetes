# datos_matrices — Small matrices

## Purpose
Small dense matrices as rows of numbers: shape, addition, scaling, transpose, multiplication, identity and 2x2 determinant, with declared shape errors. Original code; method reference: NumPy operations (BSD-3-Clause licence), with no code copied. Blood already ships the official `math` package for 2D/3D vectors and matrices; this is the lane's tabular minimum.

## Functions
- `add(a, b) -> Vec<Vec<f64>> fails { Error }`
- `multiply(a, b) -> Vec<Vec<f64>> fails { Error }`
- `transpose(a) -> Vec<Vec<f64>> fails { Error }`
- `identity(n) -> Vec<Vec<f64>>`
- `determinant_2x2(a) -> f64 fails { Error }`
- `shape(matrix) -> Shape fails { Error }`
- `scale(matrix, factor) -> Vec<Vec<f64>> fails { Error }`

## Example
```blood
let m = datos_matrices.multiply([[1.0, 2.0]], [[3.0], [4.0]])?
assert m[0][0] == 11.0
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
