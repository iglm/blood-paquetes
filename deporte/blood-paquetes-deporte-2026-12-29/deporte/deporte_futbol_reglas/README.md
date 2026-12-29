# deporte_futbol_reglas — Fútbol: reglas

## Propósito
Estructura numérica genérica de un partido de fútbol: minutos reglamentarios, tiempo añadido, jugadores restantes y margen de goles. Reglas concretas de cada competición como parámetros. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn regulation_minutes(half_minutes: f64, halves: f64) -> f64 {`
- `pub fn total_match_minutes(regulation: f64, added: f64) -> f64 {`
- `pub fn players_remaining(starters: f64, sent_off: f64) -> f64 {`
- `pub fn is_full_side(players: f64) -> bool {`
- `pub fn goal_margin(goals_for: f64, goals_against: f64) -> f64 {`
- `pub fn minutes_per_goal(minutes: f64, goals: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_futbol_reglas.regulation_minutes(45.0, 2.0) == 90.0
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
