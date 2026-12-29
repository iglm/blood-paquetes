# datos_tipos — Cell types

## Purpose
Infers the type of a text cell (empty, boolean, integer, decimal or text) and parses numbers and booleans with declared Spanish and English forms. Original code; behaviour reference: pandas `to_numeric` type inference (BSD-3-Clause licence), with no code copied.

## Functions
- `infer(cell) -> CellKind`
- `parse_number(cell) -> Option<f64>`
- `parse_bool(cell) -> Option<bool>`
- `kind_name(kind) -> str`

## Example
```blood
assert datos_tipos.infer("12.5") == .Decimal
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
