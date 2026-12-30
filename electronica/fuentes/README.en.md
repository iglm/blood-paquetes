# electronica_fuentes — Power supplies

## Purpose
Regulation, efficiency, output power and transformer VA. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `supply_regulation_percent(no_load_v, full_load_v)` — 100*(Vnl-Vfl)/Vfl %
- `supply_efficiency_percent(out_watts, in_watts)` — 100*out/in %
- `supply_output_w(volts, amps)` — V*I W
- `transformer_va_needed(volts, amps, power_factor)` — V*I/pf VA
- `supply_headroom_percent(input_v, output_v)` — 100*(Vin-Vout)/Vout % headroom

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_fuentes.supply_regulation_percent(13.2, 12.0)` = 9.999999999999995, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
