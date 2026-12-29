# deporte_arbitraje — Refereeing

## Purpose
Generic refereeing accounts: fouls and cards per match, disciplinary points with weights as parameters and decision accuracy. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn fouls_per_match(fouls: f64, matches: f64) -> f64 {`
- `pub fn cards_total(yellow_cards: f64, red_cards: f64) -> f64 {`
- `pub fn disciplinary_points(yellow_cards: f64, red_cards: f64, yellow_weight: f64, red_weight: f64) -> f64 {`
- `pub fn decisions_per_minute(decisions: f64, minutes: f64) -> f64 {`
- `pub fn decision_accuracy_ratio(correct: f64, total: f64) -> f64 {`
- `pub fn added_time_share(added_minutes: f64, total_minutes: f64) -> f64 {`

## Example
```blood
assert deporte_arbitraje.fouls_per_match(120.0, 5.0) == 24.0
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
