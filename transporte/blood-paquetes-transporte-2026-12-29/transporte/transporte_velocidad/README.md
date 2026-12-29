# transporte_velocidad — Velocidad media

## Propósito
Velocidad media, tiempo de viaje y conversiones km/h, m/s y mph (milla exacta 1,609344 km). Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn average_speed_kmh(distance_km: f64, hours: f64) -> f64 {`
- `pub fn travel_hours(distance_km: f64, speed_kmh: f64) -> f64 {`
- `pub fn distance_at_speed_km(speed_kmh: f64, hours: f64) -> f64 {`
- `pub fn kmh_to_ms(speed_kmh: f64) -> f64 {`
- `pub fn ms_to_kmh(speed_ms: f64) -> f64 {`
- `pub fn kmh_to_mph(speed_kmh: f64) -> f64 {`
- `pub fn pace_min_per_km(speed_kmh: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_velocidad.average_speed_kmh(240.0, 3.0) == 80.0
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
