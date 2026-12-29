# deporte_natacion — Natación

## Propósito
Cuentas genéricas de natación: ritmo por cien metros, largos, brazadas y virajes. Longitud de piscina como parámetro. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn pace_per_100m_seconds(seconds: f64, meters: f64) -> f64 {`
- `pub fn pool_lengths(total_meters: f64, pool_meters: f64) -> f64 {`
- `pub fn stroke_rate_per_minute(strokes: f64, minutes: f64) -> f64 {`
- `pub fn meters_per_stroke(meters: f64, strokes: f64) -> f64 {`
- `pub fn turn_count(lengths: f64) -> f64 {`
- `pub fn lap_split_seconds(total_seconds: f64, laps: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_natacion.pace_per_100m_seconds(120.0, 200.0) == 60.0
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
