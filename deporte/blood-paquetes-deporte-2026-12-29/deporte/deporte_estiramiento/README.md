# deporte_estiramiento — Estiramiento deportivo

## Propósito
Estructura genérica de estiramiento: sostenidos totales, ambos lados, ganancia de alcance y minutos semanales. Sin consejo individual. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn hold_total_seconds(holds: f64, seconds_each: f64) -> f64 {`
- `pub fn both_sides_seconds(per_side_seconds: f64) -> f64 {`
- `pub fn stretch_session_minutes(total_seconds: f64) -> f64 {`
- `pub fn reach_gain_cm(new_reach: f64, old_reach: f64) -> f64 {`
- `pub fn sport_weekly_stretch_minutes(session_minutes: f64, days: f64) -> f64 {`
- `pub fn hold_share_of_session(hold_seconds: f64, session_seconds: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_estiramiento.hold_total_seconds(6.0, 30.0) == 180.0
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
