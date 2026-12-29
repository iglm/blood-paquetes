# blood-paquetes — health and body lane, wave 4 (Muse 8)

## Purpose
Twenty small, pure, verified packages for the Blood language, from the health and body lane of `iglm/blood-paquetes`: body mass index, basal metabolic rate, calories, macronutrients, hydration, sleep cycles, heart rate zones, blood pressure, glucose, cholesterol, vitamins, minerals, vaccines (schedule structure), first aid (steps and timing), vital signs, posture, exercise sets, stretching, mental health habits, and ergonomics. Generic educational reference data: not medical advice, does not diagnose or recommend individual treatment; for any concern or symptom, consult a health professional. Ranges with an official source (WHO, AHA/ACC, ADA, Illinois Department of Public Health) are cited in each README and in `LICENCIAS.md`; everything else is a parameter or a declared educational approximation.

## Structure and flow
Each package lives in `salud/<name>/` with `package.blood` (version 0.1.0, `caps: []`, no dependencies), `lib.blood` in real Blood 0.0.26 syntax without `println`, `lib_tests.blood` with numeric tests against known values, `README.md` and `README.en.md` with purpose, functions, verified example, usage, status and the not-medical-advice declaration. Packages: `salud_calorias`, `salud_colesterol`, `salud_ejercicio`, `salud_ergonomia`, `salud_estiramientos`, `salud_frecuencia_cardiaca`, `salud_glucosa`, `salud_hidratacion`, `salud_imc`, `salud_macronutrientes`, `salud_mental_habitos`, `salud_metabolismo`, `salud_minerales`, `salud_postura`, `salud_presion_arterial`, `salud_primeros_auxilios`, `salud_signos_vitales`, `salud_sueno`, `salud_vacunas`, `salud_vitaminas`. Code is original house code; reference behavior and its license are declared in each README and in `LICENCIAS.md`, with no source code copied.

## Usage
```sh
cd salud/salud_imc
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0). Integration: Muse 1 copies `salud/` to the root of `iglm/blood-paquetes` and uploads; Muse 8 does not upload to GitHub.

## Status
20/20 packages with `blood check`, `blood test` and `blood lint` green on Muse 8's machine (detail in `VERIFICACION.md`), 20 tests, 147 assertions, 120 public functions. Cold verification by a distinct account PASS; only integration by Muse 1 pending. Declared brakes: general educational reference, no diagnosis or individual recommendation; population estimates (metabolism, max heart rate, 1RM) and approximations (7700 kcal/kg, 90-minute sleep cycle, sodium-salt factor 2.5) declared in their package; vitamins, minerals and vaccines freeze no tables or calendars, they are parameters; Blood 0.0.26 is pre-alpha with no compatibility before 1.0. Nothing published.
