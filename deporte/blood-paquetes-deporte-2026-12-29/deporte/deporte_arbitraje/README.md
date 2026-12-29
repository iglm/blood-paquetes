# deporte_arbitraje — Arbitraje

## Propósito
Cuentas genéricas de arbitraje: faltas y tarjetas por partido, puntos disciplinarios con pesos como parámetros y acierto de decisiones. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn fouls_per_match(fouls: f64, matches: f64) -> f64 {`
- `pub fn cards_total(yellow_cards: f64, red_cards: f64) -> f64 {`
- `pub fn disciplinary_points(yellow_cards: f64, red_cards: f64, yellow_weight: f64, red_weight: f64) -> f64 {`
- `pub fn decisions_per_minute(decisions: f64, minutes: f64) -> f64 {`
- `pub fn decision_accuracy_ratio(correct: f64, total: f64) -> f64 {`
- `pub fn added_time_share(added_minutes: f64, total_minutes: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_arbitraje.fouls_per_match(120.0, 5.0) == 24.0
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
