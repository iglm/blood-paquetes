# deporte_calentamiento — Calentamiento

## Propósito
Estructura genérica de calentamiento: fracción del total, minutos por ejercicio, rampa de intensidad por pasos y cumplimiento del plan. Sin consejo individual. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn warmup_share(warmup_minutes: f64, total_minutes: f64) -> f64 {`
- `pub fn drill_minutes_total(drills: f64, minutes_each: f64) -> f64 {`
- `pub fn ramp_increment(start_level: f64, end_level: f64, steps: f64) -> f64 {`
- `pub fn warmup_remaining_minutes(planned: f64, elapsed: f64) -> f64 {`
- `pub fn is_warmup_complete(elapsed: f64, planned: f64) -> bool {`
- `pub fn warmup_minutes_from_share(total_minutes: f64, share: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_calentamiento.warmup_share(15.0, 60.0) == 0.25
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
Producido por Muse 8, carril deporte (ola 6) de `iglm/blood-paquetes`, verificado en frío por cuenta distinta, pendiente solo de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen.
