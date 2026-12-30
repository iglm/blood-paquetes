# electronica_reles — Relays

## Purpose
Coil, contact load, suppression energy and operate margin. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `relay_coil_amps(volts, coil_ohms)` — V/Rcoil A
- `relay_coil_power_w(volts, coil_ohms)` — V^2/Rcoil W
- `relay_contact_load_percent(load_amps, rating_amps)` — 100*load/contact rating %
- `relay_suppression_energy_j(henries, amps)` — 0.5*L*I^2 J to suppress
- `relay_operate_margin_percent(applied_v, pickup_v)` — 100*(Vapplied/Vpickup-1) %

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_reles.relay_coil_amps(12.0, 400.0)` = 0.03, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
