# transporte_carros — Carros: mantenimiento

## Propósito
Próximo servicio, rotación y costo total por km con intervalos y precios como parámetros; sin manual de fabricante congelado. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn next_service_km(last_service_km: f64, interval_km: f64) -> f64 {`
- `pub fn km_overdue(current_km: f64, due_km: f64) -> f64 {`
- `pub fn rotation_due(since_rotation_km: f64, interval_km: f64) -> bool {`
- `pub fn total_cost_per_km(fuel_per_km: f64, maintenance_per_km: f64, tires_per_km: f64) -> f64 {`
- `pub fn annual_running_cost(km_per_year: f64, cost_per_km_value: f64) -> f64 {`
- `pub fn service_budget_monthly(annual_cost: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_carros.next_service_km(40000.0, 10000.0) == 50000.0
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
