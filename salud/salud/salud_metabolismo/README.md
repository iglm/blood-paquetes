# salud_metabolismo — Metabolismo basal

## Propósito
Estimaciones educativas de metabolismo basal (Mifflin-St Jeor y Harris-Benedict revisada) y gasto total con factor de actividad como parámetro (códigos 0–4: 1,2; 1,375; 1,55; 1,725; 1,9). Son estimaciones poblacionales, no medición individual. Código original de la casa. Referencia: Fórmulas publicadas Mifflin-St Jeor (1990) y Harris-Benedict revisada, método estándar de referencia; factores de actividad genéricos declarados como parámetro. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn bmr_mifflin_male(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn bmr_mifflin_female(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn bmr_harris_male(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn bmr_harris_female(weight_kg: f64, height_cm: f64, age_years: f64) -> f64 {`
- `pub fn activity_factor(code: i64) -> f64 fails { Error } {`
- `pub fn tdee(bmr: f64, factor: f64) -> f64 {`

## Ejemplo
```blood
assert salud_metabolismo.bmr_mifflin_male(70.0, 175.0, 30.0) == 1648.75
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril salud y cuerpo (ola 4) de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
