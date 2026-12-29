# deporte_olimpiadas — Olimpiadas: estructura

## Propósito
Estructura genérica olímpica: medallas totales, puntaje con pesos como parámetros, eventos por día y cuota de oros. Sin datos de ninguna edición concreta. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn medal_total(gold: f64, silver: f64, bronze: f64) -> f64 {`
- `pub fn medal_score(gold: f64, silver: f64, bronze: f64, gold_weight: f64, silver_weight: f64, bronze_weight: f64) -> f64 {`
- `pub fn events_per_day(events: f64, days: f64) -> f64 {`
- `pub fn gold_share(gold: f64, total_medals: f64) -> f64 {`
- `pub fn athletes_per_event(athletes: f64, events: f64) -> f64 {`
- `pub fn cycle_years_between(later_year: f64, earlier_year: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_olimpiadas.medal_total(10.0, 8.0, 7.0) == 25.0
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
