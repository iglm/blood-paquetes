# transporte_rutas — Rutas

## Propósito
Tiempo total de ruta con paradas, número de paradas por intervalo, paradas de combustible y costo total genérico. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn driving_hours(distance_km: f64, speed_kmh: f64) -> f64 {`
- `pub fn total_route_hours(distance_km: f64, speed_kmh: f64, stops: f64, minutes_per_stop: f64) -> f64 {`
- `pub fn stops_needed(distance_km: f64, interval_km: f64) -> f64 {`
- `pub fn fuel_stops(distance_km: f64, range_km_value: f64) -> f64 {`
- `pub fn route_total_cost(fuel: f64, tolls: f64, other: f64) -> f64 {`
- `pub fn cost_per_km(total: f64, distance_km: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_rutas.driving_hours(400.0, 80.0) == 5.0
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
