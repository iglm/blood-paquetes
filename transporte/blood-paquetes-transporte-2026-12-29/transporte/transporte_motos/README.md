# transporte_motos — Motos: mantenimiento

## Propósito
Intervalos de mantenimiento como parámetros: km desde el servicio, km para el próximo y costo por km; sin manual de fabricante congelado. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn km_since_service(current_km: f64, last_service_km: f64) -> f64 {`
- `pub fn km_until_service(interval_km: f64, since_km: f64) -> f64 {`
- `pub fn service_due(since_km: f64, interval_km: f64) -> bool {`
- `pub fn maintenance_cost_per_km(service_cost: f64, interval_km: f64) -> f64 {`
- `pub fn services_per_year(km_per_year: f64, interval_km: f64) -> f64 {`
- `pub fn annual_maintenance_cost(km_per_year: f64, interval_km: f64, service_cost: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_motos.km_since_service(15000.0, 12000.0) == 3000.0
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
