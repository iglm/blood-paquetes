# electronica_transformadores — Transformers

## Purpose
Turns ratio, secondary voltage, reflected impedance, efficiency and copper loss. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `transformer_turns_ratio(primary_turns, secondary_turns)` — Np/Ns turns ratio
- `transformer_secondary_v(primary_v, primary_turns, secondary_turns)` — Vp*Ns/Np secondary V
- `reflected_impedance_ohm(turns_ratio, load_ohms)` — ratio^2*Rload reflected ohm
- `transformer_efficiency_percent(out_watts, loss_watts)` — 100*out/(out+losses) %
- `copper_loss_w(amps, winding_ohms)` — I^2*Rwinding W copper loss

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_transformadores.transformer_turns_ratio(1000.0, 100.0)` = 10.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
