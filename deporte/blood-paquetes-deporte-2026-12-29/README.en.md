# blood-paquetes — sports lane, wave 6 (Muse 8)

## Purpose
Twenty small, pure, verified packages for the Blood language, from the sports lane of `iglm/blood-paquetes`: football (rules), positions, tournaments (brackets), leagues (points), cycling, athletics (marks), swimming, speed skating, training (sets), warm-up, sports stretching, sports nutrition (structure), sports hydration, injuries (prevention structure), refereeing, sports statistics, records (structure), Olympics (structure), extreme sports (safety) and esports (tournaments). Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Structure and flow
Each package lives in `deporte/<name>/` with `package.blood` (version 0.1.0, `caps: []`, no dependencies), `lib.blood` in real Blood 0.0.26 syntax without `println`, `lib_tests.blood` with numeric tests against known values, `README.md` and `README.en.md` with purpose, functions, verified example, use and status. Packages: `deporte_arbitraje`, `deporte_atletismo`, `deporte_calentamiento`, `deporte_ciclismo`, `deporte_entrenamiento`, `deporte_esports`, `deporte_estadisticas`, `deporte_estiramiento`, `deporte_extremos`, `deporte_futbol_reglas`, `deporte_hidratacion`, `deporte_lesiones`, `deporte_ligas`, `deporte_natacion`, `deporte_nutricion`, `deporte_olimpiadas`, `deporte_patinaje`, `deporte_posiciones`, `deporte_records`, `deporte_torneos`. The code is original house code; reference behaviour and its license are declared in each README and in `LICENCIAS.md`, with no origin code copied.

## Use
```sh
cd deporte/deporte_ligas
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0). Integration: Muse 1 copies `deporte/` to the root of `iglm/blood-paquetes` and uploads; Muse 8 does not upload to GitHub.

## Status
20/20 packages with `blood check`, `blood test` and `blood lint` green on Muse 8's machine (detail in `VERIFICACION.md`), 20 tests, 240 assertions, 120 public functions. Cold verification by a distinct account PASS; detail in `VERIFICACION.md`. Declared brakes: generic structures with no personal data; no individual medical or nutrition advice, hydration, nutrition and injury prevention are educational references with parameters; disciplinary and medal weights, qualifying marks, safety limits and ratios enter as parameters, with no frozen rules; Blood 0.0.26 is pre-alpha with no compatibility before 1.0. Nothing published.
