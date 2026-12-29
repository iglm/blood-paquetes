# salud_glucosa — Glucosa, rangos de referencia

## Propósito
Códigos de referencia ADA en ayunas (0 <100 mg/dL; 1: 100–125; 2: ≥126), código A1C (0 <5,7 %; 1: 5,7–6,4 %; 2: ≥6,5 %), conversión mg/dL↔mmol/L y glucosa media estimada desde A1C. Un valor aislado no diagnostica. Código original de la casa. Referencia: Rangos ADA verificados 2026-12-29 en https://diabetes.org/about-diabetes/diagnosis Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn fasting_category_code(mg_dl: f64) -> i64 {`
- `pub fn a1c_category_code(percent: f64) -> i64 {`
- `pub fn mgdl_to_mmol(mg_dl: f64) -> f64 {`
- `pub fn mmol_to_mgdl(mmol_l: f64) -> f64 {`
- `pub fn estimated_average_glucose(a1c_percent: f64) -> f64 {`
- `pub fn two_hour_category_code(mg_dl: f64) -> i64 {`

## Ejemplo
```blood
assert salud_glucosa.fasting_category_code(90.0) == 0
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
