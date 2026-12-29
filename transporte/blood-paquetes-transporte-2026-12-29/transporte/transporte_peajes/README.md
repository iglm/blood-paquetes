# transporte_peajes — Peajes

## Propósito
Totales de peajes con tarifas como parámetros: ida y vuelta, costo por km, reparto entre ocupantes y descuento. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn total_tolls(count: f64, price_each: f64) -> f64 {`
- `pub fn round_trip_tolls(count: f64, price_each: f64) -> f64 {`
- `pub fn toll_cost_per_km(total: f64, distance_km: f64) -> f64 {`
- `pub fn toll_share_per_person(total: f64, people: f64) -> f64 {`
- `pub fn tolls_with_discount(total: f64, discount_ratio: f64) -> f64 {`
- `pub fn tolls_share_of_trip(tolls: f64, trip_total: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_peajes.total_tolls(5.0, 12000.0) == 60000.0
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
