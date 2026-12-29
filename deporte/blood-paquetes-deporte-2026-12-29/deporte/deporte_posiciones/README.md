# deporte_posiciones — Posiciones

## Propósito
Reparto genérico de líneas en un equipo: total de líneas, jugadores de campo, peso de cada línea y validez de una formación de diez de campo. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn formation_outfield_total(defenders: f64, midfielders: f64, forwards: f64) -> f64 {`
- `pub fn outfield_players(total_players: f64, goalkeepers: f64) -> f64 {`
- `pub fn line_share(line_players: f64, outfield_total: f64) -> f64 {`
- `pub fn is_valid_formation(defenders: f64, midfielders: f64, forwards: f64) -> bool {`
- `pub fn defensive_ratio(defenders: f64, forwards: f64) -> f64 {`
- `pub fn average_line_size(outfield_total: f64, lines: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_posiciones.formation_outfield_total(4.0, 4.0, 2.0) == 10.0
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
