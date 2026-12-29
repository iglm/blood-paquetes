# deporte_extremos — Deportes extremos: seguridad

## Propósito
Estructura genérica de seguridad: margen sobre el límite, lista de chequeo, límite de viento, descenso y reserva. Referencia educativa, no sustituye criterio ni normas. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn safety_margin(limit_value: f64, actual_value: f64) -> f64 {`
- `pub fn checklist_ratio(done_items: f64, total_items: f64) -> f64 {`
- `pub fn within_wind_limit(wind_speed: f64, limit_speed: f64) -> bool {`
- `pub fn descent_rate_m_per_minute(vertical_meters: f64, minutes: f64) -> f64 {`
- `pub fn reserve_ratio(reserve_amount: f64, planned_amount: f64) -> f64 {`
- `pub fn exposure_share(exposed_minutes: f64, total_minutes: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_extremos.safety_margin(40.0, 32.0) == 8.0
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
