# electronica_cables_calibres — Cables and gauges

## Purpose
Copper resistance, voltage drop and AWG diameter. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `awg_diameter_mm(awg)` — 0.127*92^((36-AWG)/39) mm
- `awg_area_mm2(awg)` — pi*d^2/4 mm2
- `copper_resistance_ohm(length_m, area_mm2)` — rho*L/A ohm, rho=0.0175
- `cable_voltage_drop_v(amps, length_m, area_mm2)` — 2*I*rho*L/A V (round trip)
- `cable_drop_percent(amps, length_m, area_mm2, supply_volts)` — 100*drop/V %

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_cables_calibres.awg_diameter_mm(12.0)` = 2.052525388493948, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
