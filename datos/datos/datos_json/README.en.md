# datos_json — Minimal JSON: parse and encode

## Purpose
Parses and encodes JSON (null, boolean, number, text, list and object with key order preserved) with a small pure recursive parser. Original code; behaviour reference: Python's `json` module (PSF License v2) and RFC 8259. Blood already ships full `std.json`; this package is the lane's readable minimum, with no dependencies.

## Functions
- `parse(text) -> Value fails { Error }`
- `encode(value) -> str`
- `as_number(value) -> Option<f64>`
- `as_text(value) -> Option<str>`
- `len(value) -> u64`

## Example
```blood
let value = datos_json.parse("{\"kg\": 12.5}")?
assert datos_json.len(value) == 1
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
