# deporte_ligas — Ligas: puntos

## Propósito
Cuenta genérica de liga con el sistema común 3-1-0 declarado: puntos, ritmo por partido, invictos y máximo alcanzable. Otro sistema entra recalculando fuera. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn league_points(wins: f64, draws: f64) -> f64 {`
- `pub fn points_per_match(points: f64, matches: f64) -> f64 {`
- `pub fn win_ratio(wins: f64, matches: f64) -> f64 {`
- `pub fn unbeaten_matches(wins: f64, draws: f64) -> f64 {`
- `pub fn max_points_remaining(matches_left: f64) -> f64 {`
- `pub fn points_gap(leader_points: f64, team_points: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_ligas.league_points(10.0, 5.0) == 35.0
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
