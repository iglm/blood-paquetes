# deporte_entrenamiento — Entrenamiento: series

## Propósito
Estructura genérica de series: volumen de carga, repeticiones totales, descansos entre series y progresión semanal. Sin consejo individual. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn series_volume_load(sets: f64, reps: f64, load_kg: f64) -> f64 {`
- `pub fn total_repetitions(sets: f64, reps: f64) -> f64 {`
- `pub fn rest_between_sets_seconds(sets: f64, rest_seconds: f64) -> f64 {`
- `pub fn session_total_minutes(work_minutes: f64, rest_minutes: f64) -> f64 {`
- `pub fn load_progression_percent(old_load: f64, new_load: f64) -> f64 {`
- `pub fn weekly_series_volume(session_volume: f64, sessions: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_entrenamiento.series_volume_load(4.0, 8.0, 60.0) == 1920.0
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
