# deporte_estadisticas — Estadísticas deportivas

## Propósito
Estadísticas genéricas de partido: posesión, acierto de tiro, conversión, pases, diferencia de goles esperados y ritmo por noventa minutos. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn possession_share(team_minutes: f64, total_minutes: f64) -> f64 {`
- `pub fn shot_accuracy(on_target: f64, shots: f64) -> f64 {`
- `pub fn shot_conversion(goals: f64, shots: f64) -> f64 {`
- `pub fn pass_completion(completed: f64, attempted: f64) -> f64 {`
- `pub fn xg_difference(expected_goals: f64, goals: f64) -> f64 {`
- `pub fn per_ninety(value: f64, minutes: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_estadisticas.possession_share(54.0, 90.0) == 0.6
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
