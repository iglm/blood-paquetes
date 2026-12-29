# transporte_distancias — Distancias

## Propósito
Conversiones exactas de distancia (milla terrestre 1,609344 km y milla náutica 1,852 km, definiciones exactas) y distancia de ruta por tramos con factor de rodeo. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn km_to_miles(km: f64) -> f64 {`
- `pub fn miles_to_km(miles: f64) -> f64 {`
- `pub fn km_to_nautical_miles(km: f64) -> f64 {`
- `pub fn nautical_miles_to_km(nmi: f64) -> f64 {`
- `pub fn route_distance_km(a: f64, b: f64, c: f64) -> f64 {`
- `pub fn detour_ratio(route_km: f64, straight_km: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_distancias.km_to_miles(1.609344) == 1.0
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
