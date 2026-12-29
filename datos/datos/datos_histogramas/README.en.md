# datos_histogramas — Histograms

## Purpose
Equal-width histogram between minimum and maximum, with the maximum inside the last bin, edges and relative frequencies. Original code; method reference: `numpy.histogram` (NumPy BSD-3-Clause licence), with no code copied.

## Functions
- `histogram(xs, bins) -> Histogram fails { Error }`
- `relative_frequencies(histogram) -> Vec<f64>`

## Example
```blood
let h = datos_histogramas.histogram([0.0, 1.0, 2.0, 3.0], 2)?
assert h.counts == [2, 2]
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
