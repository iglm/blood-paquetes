# electronica_resistencias_serie_paralelo — Series-parallel resistors

## Purpose
Mixed equivalent, current, divider and branch power. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `mixed_equivalent_ohm(r_series, r_par1, r_par2)` — Rs + Rp1*Rp2/(Rp1+Rp2) ohm
- `mixed_total_amps(volts, r_series, r_par1, r_par2)` — V/Req total A
- `divider_output_v(volts, r_top, r_bottom)` — V*Rbottom/(Rtop+Rbottom) divider
- `parallel_branch_power_w(volts, r_par1, r_par2)` — V^2*(1/Rp1+1/Rp2) W in parallel pair
- `parallel_three_ohm(r1, r2, r3)` — 1/(1/R1+1/R2+1/R3) ohm

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_resistencias_serie_paralelo.mixed_equivalent_ohm(100.0, 200.0, 200.0)` = 200.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
