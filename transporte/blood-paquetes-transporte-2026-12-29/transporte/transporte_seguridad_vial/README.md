# transporte_seguridad_vial — Seguridad vial

## Propósito
Distancia de reacción y de frenado con tiempo de reacción y fricción como parámetros (g = 9,80665 m/s² exacto convencional); referencia educativa, no sustituye normas ni criterio de conducción. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn reaction_distance_m(speed_kmh: f64, reaction_seconds: f64) -> f64 {`
- `pub fn braking_distance_m(speed_kmh: f64, friction: f64) -> f64 {`
- `pub fn stopping_distance_m(speed_kmh: f64, reaction_seconds: f64, friction: f64) -> f64 {`
- `pub fn following_gap_m(speed_kmh: f64, gap_seconds: f64) -> f64 {`
- `pub fn kinetic_energy_ratio(speed_a: f64, speed_b: f64) -> f64 {`
- `pub fn speed_after_braking_kmh(speed_kmh: f64, friction: f64, distance_m: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_seguridad_vial.reaction_distance_m(72.0, 1.0) == 20.0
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
