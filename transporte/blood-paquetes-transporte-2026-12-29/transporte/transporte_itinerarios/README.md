# transporte_itinerarios — Itinerarios

## Propósito
Estructura genérica de itinerario: días, noches, holgura y ajuste de actividades, sin reservas reales ni datos personales. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn trip_days(start_day: f64, end_day: f64) -> f64 {`
- `pub fn trip_nights(days: f64) -> f64 {`
- `pub fn slack_minutes(available: f64, planned: f64) -> f64 {`
- `pub fn buffer_ratio(slack: f64, planned: f64) -> f64 {`
- `pub fn activities_fit(planned_minutes: f64, available_minutes: f64) -> bool {`
- `pub fn minutes_per_activity(total_minutes: f64, activities: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_itinerarios.trip_days(10.0, 14.0) == 5.0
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
