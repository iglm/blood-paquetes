# deporte_records — Récords: estructura

## Propósito
Estructura genérica de récords: margen, porcentaje, antigüedad, intentos restantes y superación en tiempo o distancia. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn record_margin(old_record: f64, new_record: f64) -> f64 {`
- `pub fn record_percent_change(old_record: f64, new_record: f64) -> f64 {`
- `pub fn record_age_years(current_year: f64, set_year: f64) -> f64 {`
- `pub fn attempts_remaining(max_attempts: f64, used_attempts: f64) -> f64 {`
- `pub fn beats_time_record(new_time: f64, record_time: f64) -> bool {`
- `pub fn beats_distance_record(new_distance: f64, record_distance: f64) -> bool {`

## Ejemplo
```blood
assert deporte_records.record_margin(10.0, 9.8) == 0.1999999999999993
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
