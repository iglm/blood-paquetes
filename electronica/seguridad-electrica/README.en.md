# electronica_seguridad_electrica — Electrical safety

## Purpose
Body current, touch voltage, earth fault and RCD threshold. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `body_current_ma(volts, body_ohms)` — 1000*V/Rbody mA
- `touch_voltage_v(fault_amps, earth_ohms)` — Ifault*Rearth touch V
- `earth_fault_amps(volts, source_ohms, earth_ohms)` — V/(Rsource+Rearth) fault A
- `let_through_i2t(fault_amps, seconds)` — I^2*t A2s let-through
- `rcd_threshold_percent(leakage_ma)` — 100*leakage/30 mA % of RCD threshold

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_seguridad_electrica.body_current_ma(120.0, 1000.0)` = 120.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
