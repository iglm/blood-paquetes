# deporte_olimpiadas — Olympics: structure

## Purpose
Generic Olympic structure: total medals, score with weights as parameters, events per day and gold share. No data from any concrete edition. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn medal_total(gold: f64, silver: f64, bronze: f64) -> f64 {`
- `pub fn medal_score(gold: f64, silver: f64, bronze: f64, gold_weight: f64, silver_weight: f64, bronze_weight: f64) -> f64 {`
- `pub fn events_per_day(events: f64, days: f64) -> f64 {`
- `pub fn gold_share(gold: f64, total_medals: f64) -> f64 {`
- `pub fn athletes_per_event(athletes: f64, events: f64) -> f64 {`
- `pub fn cycle_years_between(later_year: f64, earlier_year: f64) -> f64 {`

## Example
```blood
assert deporte_olimpiadas.medal_total(10.0, 8.0, 7.0) == 25.0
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
