# deporte_nutricion — Sports nutrition: structure

## Purpose
Generic macronutrient structure with declared Atwater 4/4/9 factors and ratios as parameters. Not individual nutrition advice. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn carb_grams_from_share(kcal: f64, share: f64) -> f64 {`
- `pub fn protein_grams_from_share(kcal: f64, share: f64) -> f64 {`
- `pub fn fat_grams_from_share(kcal: f64, share: f64) -> f64 {`
- `pub fn meal_kcal_from_macros(carb_g: f64, protein_g: f64, fat_g: f64) -> f64 {`
- `pub fn macro_share_sum(carb_share: f64, protein_share: f64, fat_share: f64) -> f64 {`
- `pub fn shares_sum_to_one(carb_share: f64, protein_share: f64, fat_share: f64) -> bool {`

## Example
```blood
assert deporte_nutricion.carb_grams_from_share(2000.0, 0.5) == 250.0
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
