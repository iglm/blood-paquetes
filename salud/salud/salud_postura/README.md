# salud_postura — Postura

## Propósito
Geometría educativa de postura: desviación angular frente a un objetivo parámetro, momento de cabeza adelantada (masa·g·desplazamiento), puntuación de chequeos y pausas por tiempo sentado. No evalúa ni trata dolor. Código original de la casa. Referencia: Geometría y mecánica básicas con g=9,81; objetivos angulares como parámetros. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn angle_deviation(measured_deg: f64, target_deg: f64) -> f64 {`
- `pub fn head_forward_moment(mass_kg: f64, offset_m: f64) -> f64 {`
- `pub fn checklist_score_percent(passed: f64, total: f64) -> f64 fails { Error } {`
- `pub fn sitting_breaks(sitting_minutes: f64, interval_minutes: f64) -> f64 fails { Error } {`
- `pub fn screen_distance_ratio(distance_cm: f64, screen_height_cm: f64) -> f64 fails { Error } {`
- `pub fn symmetry_difference_percent(left: f64, right: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_postura.angle_deviation(105.0, 90.0) == 15.0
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
