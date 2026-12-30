# electronica_energia — Electrical energy

## Purpose
kWh consumption, cost, emissions, efficiency and payback. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `energy_kwh(watts, hours)` — W*h/1000 kWh
- `energy_cost(watts, hours, price_per_kwh)` — kWh*price
- `energy_co2_kg(watts, hours, kg_per_kwh)` — kWh*kgCO2/kWh
- `conversion_efficiency_percent(out_watts, in_watts)` — 100*out/in %
- `payback_years(investment, monthly_saving)` — investment/(monthly saving*12) years

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_energia.energy_kwh(100.0, 10.0)` = 1.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
