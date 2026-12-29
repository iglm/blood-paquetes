# transporte_trenes — Trenes

## Propósito
Tarifa ferroviaria genérica, punto de equilibrio de un abono, velocidad media con paradas y holgura de andén como parámetro. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn rail_fare_total(passengers: f64, fare_each: f64) -> f64 {`
- `pub fn pass_break_even_trips(pass_price: f64, fare_each: f64) -> f64 {`
- `pub fn average_speed_with_stops(distance_km: f64, moving_hours: f64, stop_hours: f64) -> f64 {`
- `pub fn platform_slack_minutes(arrival_minute: f64, departure_minute: f64, transfer_minutes: f64) -> f64 {`
- `pub fn fare_per_km_rail(fare: f64, distance_km: f64) -> f64 {`
- `pub fn pass_savings(trips: f64, fare_each: f64, pass_price: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_trenes.rail_fare_total(2.0, 80000.0) == 160000.0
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
