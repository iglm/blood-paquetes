# transporte_consumo — Consumo de combustible

## Propósito
Consumo por 100 km, autonomía, costo del viaje y emisiones con factor como parámetro (sin congelar factor oficial). Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn liters_for_trip(distance_km: f64, liters_per_100km: f64) -> f64 {`
- `pub fn consumption_per_100km(liters: f64, distance_km: f64) -> f64 {`
- `pub fn km_per_liter(distance_km: f64, liters: f64) -> f64 {`
- `pub fn range_km(tank_liters: f64, liters_per_100km: f64) -> f64 {`
- `pub fn fuel_cost(distance_km: f64, liters_per_100km: f64, price_per_liter: f64) -> f64 {`
- `pub fn emissions_kg(liters: f64, kg_per_liter: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_consumo.liters_for_trip(250.0, 8.0) == 20.0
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
