# matematicas_permutaciones — Permutations

## Purpose
Permutations with and without repetition, circular permutations and multinomials by product of combinations, with declared overflow guards. Original house code. Method reference: Python `fractions`, `decimal`, `math` and `statistics` modules (PSF License v2), no code copied.

## Functions
- `factorial(n: u64) -> u64 fails { Error } {`
- `permutations(n: u64, k: u64) -> u64 fails { Error } {`
- `with_repetition(n: u64, k: u64) -> u64 fails { Error } {`
- `circular(n: u64) -> u64 fails { Error } {`
- `multinomial(total: u64, groups: [u64]) -> u64 fails { Error } {`

## Example
```blood
assert matematicas_permutaciones.permutations(10, 3)? == 720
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
