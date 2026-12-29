# transporte_visas — Visas (estructura)

## Propósito
Estructura genérica de estancia con límites como parámetros (días permitidos, ventana, entradas); sin normas de país congeladas ni datos personales. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn stay_days(entry_day: f64, exit_day: f64) -> f64 {`
- `pub fn days_left(allowed_days: f64, used_days: f64) -> f64 {`
- `pub fn overstay_days(used_days: f64, allowed_days: f64) -> f64 {`
- `pub fn entries_remaining(allowed_entries: f64, used_entries: f64) -> f64 {`
- `pub fn window_used_ratio(used_days: f64, window_days: f64) -> f64 {`
- `pub fn within_limit(used_days: f64, allowed_days: f64) -> bool {`

## Ejemplo
```blood
assert transporte_visas.stay_days(100.0, 109.0) == 10.0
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
