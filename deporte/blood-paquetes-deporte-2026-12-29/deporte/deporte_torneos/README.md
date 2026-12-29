# deporte_torneos — Torneos: llaves

## Propósito
Estructura genérica de llaves de eliminación: partidos de eliminación simple, descansos por cuadro, agregado de ida y vuelta y necesidad de desempate. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn single_elimination_matches(teams: f64) -> f64 {`
- `pub fn bracket_byes(draw_size: f64, teams: f64) -> f64 {`
- `pub fn two_leg_aggregate(first_leg: f64, second_leg: f64) -> f64 {`
- `pub fn aggregate_margin(aggregate_a: f64, aggregate_b: f64) -> f64 {`
- `pub fn needs_tiebreak(aggregate_a: f64, aggregate_b: f64) -> bool {`
- `pub fn matches_per_round(teams_in_round: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_torneos.single_elimination_matches(16.0) == 15.0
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
