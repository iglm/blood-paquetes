# transporte_vuelos — Vuelos y escalas

## Propósito
Tiempos de vuelo con escala, conexión mínima como parámetro y holgura; sin horarios ni reservas reales. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn total_travel_minutes(leg1: f64, layover: f64, leg2: f64) -> f64 {`
- `pub fn layover_minutes(arrival_minute: f64, departure_minute: f64) -> f64 {`
- `pub fn meets_min_connection(layover: f64, minimum: f64) -> bool {`
- `pub fn connection_slack(layover: f64, minimum: f64) -> f64 {`
- `pub fn flying_minutes(total: f64, layover: f64) -> f64 {`
- `pub fn layover_share(layover: f64, total: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_vuelos.total_travel_minutes(120.0, 90.0, 180.0) == 390.0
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
Producido por Muse 8, carril transporte y viajes (ola 5) de `iglm/blood-paquetes`, verificado en frío por cuenta distinta, pendiente solo de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen.
