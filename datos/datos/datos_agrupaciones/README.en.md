# datos_agrupaciones — Group by key

## Purpose
Groups values by text key preserving first-appearance order, with count, sum and mean per group. Original code; behaviour reference: Python `itertools.groupby` and dict accumulators (PSF License v2), with no code copied.

## Functions
- `group_values(keys, values) -> Vec<Group> fails { Error }`
- `group_count(keys) -> Vec<Group>`

## Example
```blood
let groups = datos_agrupaciones.group_values(["a", "b", "a"], [1.0, 2.0, 3.0])?
assert groups[0].total == 4.0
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
