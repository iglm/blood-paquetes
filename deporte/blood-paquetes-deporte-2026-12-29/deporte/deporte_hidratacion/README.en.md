# deporte_hidratacion — Sports hydration

## Purpose
Generic educational sports-hydration accounts: sweat loss, replacement and mass percentage. Not individual medical advice. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn sweat_loss_kg(mass_before: f64, mass_after: f64, intake_kg: f64) -> f64 {`
- `pub fn fluid_plan_ml(rate_ml_per_hour: f64, hours: f64) -> f64 {`
- `pub fn replacement_ratio(intake: f64, loss: f64) -> f64 {`
- `pub fn bottle_count(total_ml: f64, bottle_ml: f64) -> f64 {`
- `pub fn sodium_total_mg(liters: f64, mg_per_liter: f64) -> f64 {`
- `pub fn mass_loss_percent(loss_kg: f64, mass_kg: f64) -> f64 {`

## Example
```blood
assert deporte_hidratacion.sweat_loss_kg(70.0, 68.5, 1.0) == 2.5
```
The example is verified in `lib_tests.blood` with known numeric values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, sports lane (wave 6) of `iglm/blood-paquetes`, cold-verified by a distinct account, pending only integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no origin code was copied.
