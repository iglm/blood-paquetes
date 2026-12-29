# datos_unidades — Numeric units

## Purpose
Length, mass, area and temperature conversions with declared exact factors (inch = 25.4 mm, pound = 0.45359237 kg, acre = 4046.8564224 m²). Original code; factors from exact SI and imperial definitions.

## Functions
- `convert_length(value, from, to) -> f64`
- `convert_mass(value, from, to) -> f64`
- `convert_area(value, from, to) -> f64`
- `celsius_to_fahrenheit(c) -> f64`
- `fahrenheit_to_celsius(f) -> f64`
- `celsius_to_kelvin(c) -> f64`

## Example
```blood
assert datos_unidades.convert_length(1.0, .Kilometer, .Meter) == 1000.0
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
