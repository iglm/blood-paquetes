# electronica_transistores — Transistors

## Purpose
Collector current, transconductance, dissipation, base resistor and gain in dB. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `collector_amps(beta, base_amps)` — beta*Ib collector A
- `transconductance_s(collector_amps, thermal_volts)` — Ic/Vt S transconductance
- `transistor_power_w(vce, collector_amps)` — Vce*Ic W dissipation
- `base_resistor_ohm(supply_v, vbe, base_amps)` — (Vs-Vbe)/Ib ohm base
- `voltage_gain_db(gain)` — 20*log10(gain) dB

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_transistores.collector_amps(100.0, 0.001)` = 0.1, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
