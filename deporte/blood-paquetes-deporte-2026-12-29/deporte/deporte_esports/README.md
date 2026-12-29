# deporte_esports — E-sports: torneos

## Propósito
Estructura genérica de torneos de e-sports: victorias para ganar una serie, mapas, KDA y reparto de premio como parámetro. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn series_wins_needed(best_of: f64) -> f64 {`
- `pub fn map_win_ratio(maps_won: f64, maps_played: f64) -> f64 {`
- `pub fn round_difference(rounds_won: f64, rounds_lost: f64) -> f64 {`
- `pub fn kda_ratio(kills: f64, deaths: f64, assists: f64) -> f64 {`
- `pub fn prize_share_amount(prize_pool: f64, share: f64) -> f64 {`
- `pub fn win_streak_ratio(streak_wins: f64, matches: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_esports.series_wins_needed(5.0) == 3.0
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
