# transporte_barcos — Barcos

## Propósito
Nudos y millas náuticas exactas (1 nudo = 1,852 km/h), tiempo de travesía y tarifa genérica de ferry. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn knots_to_kmh(knots: f64) -> f64 {`
- `pub fn kmh_to_knots(speed_kmh: f64) -> f64 {`
- `pub fn crossing_hours(distance_nmi: f64, speed_knots: f64) -> f64 {`
- `pub fn ferry_fare_total(passengers: f64, fare_each: f64, vehicle_fee: f64) -> f64 {`
- `pub fn distance_in_hours(speed_knots: f64, hours: f64) -> f64 {`
- `pub fn fuel_per_nmi(liters: f64, distance_nmi: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_barcos.knots_to_kmh(10.0) == 18.52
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
