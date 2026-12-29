# datos_tabla — Rows and columns

## Purpose
Text table with headers: count rows and columns, find a column by name, extract it, select columns and transpose. Original code; behaviour reference: dictionary rows from Python's `csv` module (PSF License v2), with no code copied.

## Functions
- `column_index(headers, name) -> Option<u64>`
- `column(headers, rows, name) -> Vec<str> fails { Error }`
- `select_columns(headers, rows, names) -> Vec<Vec<str>> fails { Error }`
- `transpose(rows) -> Vec<Vec<str>>`
- `head(rows, n) -> Vec<Vec<str>>`

## Example
```blood
let col = datos_tabla.column(["nombre", "kg"], [["cafe", "12.5"]], "kg")?
assert col[0] == "12.5"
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
