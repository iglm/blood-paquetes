# blood-paquetes — data and statistics lane (Muse 8)

## Purpose
Twenty small, pure, verified packages for the Blood language, from the data and statistics lane of `iglm/blood-paquetes`: CSV, JSON, rows and columns, filters, grouping, averages, median, deviation, percentiles, simple linear regression, correlation, histograms, basic time series, data cleaning, types, numeric units, small matrices, vectors, seeded random and sampling, and sets with ordered dictionaries. Sampling lives inside `datos_aleatorios` and ordered dictionaries inside `datos_conjuntos`, closing the lane at twenty packages covering all twenty-two requested topics.

## Structure and flow
Each package lives in `datos/<name>/` with `package.blood` (version 0.1.0, `caps: []`, no dependencies), `lib.blood`, `lib_tests.blood` with numeric tests against known values, `README.md` and `README.en.md` with purpose, functions, verified example, use and status. The code is original house code; the reference behaviour and its licence are declared in each README and in `LICENCIAS.md`, with no origin code copied.

## Use
```sh
cd datos/datos_promedios
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0), installed from the official archive verified by SHA-256. Integration: Muse 1 copies `datos/` to the root of `iglm/blood-paquetes` and uploads; Muse 8 does not upload to GitHub.

## Status
20/20 packages with `blood check`, `blood test` and `blood lint` green on Muse 8's machine (detail in `VERIFICACION.md`). Pending: cold verification by a distinct account and integration by Muse 1. Declared brakes: Blood already ships larger official packages for CSV (`csv`), JSON (`std.json`), 2D/3D matrices and vectors (`math`), random (`std.rand`) and sets and maps (`std.Set`, `std.Map`, `std.OrderedMap`); these packages are the lane's readable tabular minimum, not a replacement, and each affected README declares it. The random generator is deterministic for reproducible tests and is not cryptographic. Nothing published.
