# electronica_fusibles — Fuses

## Purpose
I2t, temperature derating, blow time and dissipation. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `fuse_i2t(amps, seconds)` — I^2*t A2s
- `fuse_derated_amps(rating_amps, derate_factor)` — rating*derate factor A
- `fuse_blow_time_s(i2t, amps)` — I2t/I^2 s
- `fuse_load_percent(load_amps, rating_amps)` — 100*load/rating %
- `fuse_dissipation_w(amps, ohms)` — I^2*R W

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_fusibles.fuse_i2t(10.0, 0.1)` = 10.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
