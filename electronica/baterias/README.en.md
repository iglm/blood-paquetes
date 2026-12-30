# electronica_baterias — Batteries

## Purpose
Battery energy, runtime, C-rate, series voltage and charge time. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `battery_energy_wh(volts, amp_hours)` — V*Ah Wh
- `battery_runtime_h(volts, amp_hours, load_watts)` — V*Ah/W h
- `battery_c_rate_amps(c_rate, amp_hours)` — C-rate*Ah A
- `battery_series_voltage(cells, cell_volts)` — cells*Vcell
- `battery_charge_time_h(amp_hours, charge_amps, efficiency)` — Ah/(A*efficiency) h

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_baterias.battery_energy_wh(12.0, 100.0)` = 1200.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
