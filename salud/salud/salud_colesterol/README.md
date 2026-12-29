# salud_colesterol — Colesterol, rangos de referencia

## Propósito
Códigos de referencia educativos para colesterol total, LDL, HDL y triglicéridos en adultos, colesterol no-HDL, LDL estimado por Friedewald y cociente total/HDL. Un perfil aislado no diagnostica ni decide tratamiento. La estimación de Friedewald pierde validez con triglicéridos altos. Código original de la casa. Referencia: Niveles deseables adultos total <200, LDL <100, HDL ≥60, triglicéridos <150 mg/dL, referencia del Departamento de Salud Pública de Illinois verificada 2026-12-29 en https://dph.illinois.gov/topics-services/diseases-and-conditions/heart-stroke/know-your-numbers.html Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn total_category_code(mg_dl: f64) -> i64 {`
- `pub fn ldl_category_code(mg_dl: f64) -> i64 {`
- `pub fn hdl_category_code(mg_dl: f64) -> i64 {`
- `pub fn triglycerides_category_code(mg_dl: f64) -> i64 {`
- `pub fn non_hdl(total: f64, hdl: f64) -> f64 {`
- `pub fn friedewald_ldl(total: f64, hdl: f64, triglycerides: f64) -> f64 {`
- `pub fn total_hdl_ratio(total: f64, hdl: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_colesterol.total_category_code(180.0) == 0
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
