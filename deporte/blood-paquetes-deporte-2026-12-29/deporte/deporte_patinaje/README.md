# deporte_patinaje — Patinaje de velocidad

## Propósito
Cuentas genéricas de patinaje de velocidad: velocidad de vuelta, vueltas por distancia, brecha en metros y margen de llegada. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn lap_speed_kmh(lap_meters: f64, lap_seconds: f64) -> f64 {`
- `pub fn laps_for_distance(total_meters: f64, lap_meters: f64) -> f64 {`
- `pub fn race_seconds_from_laps(laps: f64, lap_seconds: f64) -> f64 {`
- `pub fn gap_meters(speed_m_per_s: f64, gap_seconds: f64) -> f64 {`
- `pub fn average_lap_seconds(total_seconds: f64, laps: f64) -> f64 {`
- `pub fn finish_margin_seconds(second_time: f64, winner_time: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_patinaje.lap_speed_kmh(400.0, 40.0) == 36.0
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
