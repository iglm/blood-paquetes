# datos_conjuntos — Sets and ordered dictionaries

## Purpose
Set operations over duplicate-free text (union, intersection, difference, symmetric difference, subset) and an insertion-ordered dictionary with text keys and numeric values. Original code; behaviour reference: Python `set` and ordered `dict` (PSF License v2), with no code copied. Blood ships `std.Set`, `std.Map` and `std.OrderedMap`; this package is the lane's readable tabular version.

## Functions
- `union(a, b) -> Vec<str>`
- `intersection(a, b) -> Vec<str>`
- `difference(a, b) -> Vec<str>`
- `symmetric_difference(a, b) -> Vec<str>`
- `is_subset(a, b) -> bool`
- `OrderedDict.new() -> OrderedDict`
- `set(mut dict, key, value)`
- `get(dict, key) -> Option<f64>`
- `keys(dict) -> Vec<str>`
- `dedupe(items) -> Vec<str>`
- `remove(mut dict, key) -> bool`
- `len(dict) -> u64`

## Example
```blood
assert datos_conjuntos.union(["a", "b"], ["b", "c"]) == ["a", "b", "c"]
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
