# deporte_ciclismo — Ciclismo

## Propósito
Cuentas genéricas de ciclismo de ruta: velocidad media, horas de etapa, pendiente porcentual y desnivel por kilómetro. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn avg_speed_kmh(distance_km: f64, hours: f64) -> f64 {`
- `pub fn stage_hours(distance_km: f64, speed_kmh: f64) -> f64 {`
- `pub fn gradient_percent(rise_m: f64, run_m: f64) -> f64 {`
- `pub fn total_stage_km(a: f64, b: f64, c: f64) -> f64 {`
- `pub fn time_gap_minutes(gap_seconds: f64) -> f64 {`
- `pub fn elevation_per_km(elevation_m: f64, distance_km: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_ciclismo.avg_speed_kmh(180.0, 4.5) == 40.0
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
