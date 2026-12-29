# deporte_lesiones — Lesiones: prevención, estructura

## Propósito
Estructura genérica de carga y descanso para prevención: saltos de carga, razón agudo/crónico y días de descanso. No diagnostica ni es consejo médico. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn load_spike_ratio(this_week_load: f64, last_week_load: f64) -> f64 {`
- `pub fn acute_chronic_ratio(acute_load: f64, chronic_load: f64) -> f64 {`
- `pub fn rest_day_ratio(rest_days: f64, total_days: f64) -> f64 {`
- `pub fn progression_percent(old_load: f64, new_load: f64) -> f64 {`
- `pub fn days_between_sessions(sessions_per_week: f64) -> f64 {`
- `pub fn within_load_cap(planned_load: f64, cap_load: f64) -> bool {`

## Ejemplo
```blood
assert deporte_lesiones.load_spike_ratio(110.0, 100.0) == 1.1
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
