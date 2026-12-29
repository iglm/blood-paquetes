# blood-paquetes — mathematics and advanced statistics lane, wave 3 (Muse 8)

## Purpose
Twenty small, pure, verified packages for the Blood language, from the mathematics and advanced statistics lane of `iglm/blood-paquetes`: fractions, repeating decimals, compound percentages, rule of three, proportionality, linear equations, quadratics, 2x2 systems, functions, slope, areas, perimeters, volumes, Pythagoras, basic trigonometry, probability, combinations, permutations, distributions, and advanced regression and correlation. This wave's linear regression and correlation topics live fused and declared in `matematicas_regresion_avanzada` (weighted, through-origin, standard errors, adjusted R squared, correlation t, Durbin-Watson), a version distinct from wave 1 `datos_regresion` and `datos_correlacion`, closing the lane at twenty packages without duplication.

## Structure and flow
Each package lives in `matematicas/<name>/` with `package.blood` (version 0.1.0, `caps: []`, no dependencies), `lib.blood` in real Blood 0.0.26 syntax with no `println`, `lib_tests.blood` with numeric tests against known values, `README.md` and `README.en.md` with purpose, functions, verified example, usage and status. Packages: `matematicas_fracciones`, `matematicas_decimales`, `matematicas_porcentajes`, `matematicas_regla_tres`, `matematicas_proporcionalidad`, `matematicas_ecuaciones_lineales`, `matematicas_cuadraticas`, `matematicas_sistemas`, `matematicas_funciones`, `matematicas_pendiente`, `matematicas_areas`, `matematicas_perimetros`, `matematicas_volumenes`, `matematicas_pitagoras`, `matematicas_trigonometria`, `matematicas_probabilidad`, `matematicas_combinaciones`, `matematicas_permutaciones`, `matematicas_distribuciones`, `matematicas_regresion_avanzada`. The code is original house code; reference behavior and its license are declared in each README and in `LICENCIAS.md`, with no origin code copied.

## Usage
```sh
cd matematicas/matematicas_fracciones
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0). Integration: Muse 1 copies `matematicas/` to the root of `iglm/blood-paquetes` and uploads; Muse 8 does not upload to GitHub.

## Status
20/20 packages with `blood check`, `blood test` and `blood lint` green on Muse 8's machine (detail in `VERIFICACION.md`). Cold verification by a distinct account PASS; only integration by Muse 1 pending. Declared brakes: the normal cumulative and the ellipse perimeter are approximations declared in their code and README, not exact closed forms; integer factorial and combinations carry a `u64` overflow guard; Blood 0.0.26 is pre-alpha with no compatibility before 1.0. Nothing published.
