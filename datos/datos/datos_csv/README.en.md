# datos_csv — CSV: read and write

## Purpose
Parses and writes CSV with quoted fields, embedded commas, doubled quotes and CRLF or LF line breaks. Original code; reference behaviour is Python's `csv` module (PSF License v2), with no code copied. Blood already ships a larger official `csv` package; this is the data lane's pure minimum.

## Functions
- `parse(text) -> Vec<Vec<str>> fails { Error, std.Malformed }`
- `write(rows) -> str`

## Example
```blood
let rows = datos_csv.parse("nombre,kg\ncafe,12.5\n")?
assert rows[1][0] == "cafe"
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
