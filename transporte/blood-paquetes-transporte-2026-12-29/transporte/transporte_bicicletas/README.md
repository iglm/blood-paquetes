# transporte_bicicletas — Bicicletas

## Propósito
Relación de marchas, desarrollo por pedalada y velocidad por cadencia con circunferencia de rueda como parámetro. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn gear_ratio(chainring_teeth: f64, cog_teeth: f64) -> f64 {`
- `pub fn development_meters(ratio: f64, wheel_circumference_m: f64) -> f64 {`
- `pub fn speed_kmh_at_cadence(development_m: f64, cadence_rpm: f64) -> f64 {`
- `pub fn cadence_for_speed(speed_kmh: f64, development_m: f64) -> f64 {`
- `pub fn ride_hours(distance_km: f64, speed_kmh: f64) -> f64 {`
- `pub fn energy_kcal(hours: f64, kcal_per_hour: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_bicicletas.gear_ratio(44.0, 11.0) == 4.0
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
