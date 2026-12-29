# transporte_pasaportes — Pasaportes (estructura)

## Propósito
Estructura genérica de vigencia documental con días como números de día: días restantes, regla de meses como parámetro y páginas; sin datos personales ni normas de país congeladas. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn days_remaining(expiry_day: f64, today_day: f64) -> f64 {`
- `pub fn meets_validity_rule(expiry_day: f64, travel_day: f64, required_days: f64) -> bool {`
- `pub fn validity_used_ratio(issued_day: f64, today_day: f64, expiry_day: f64) -> f64 {`
- `pub fn pages_remaining(total_pages: f64, used_pages: f64) -> f64 {`
- `pub fn renew_by_day(expiry_day: f64, required_days: f64) -> f64 {`
- `pub fn is_expired(expiry_day: f64, today_day: f64) -> bool {`

## Ejemplo
```blood
assert transporte_pasaportes.days_remaining(1000.0, 800.0) == 200.0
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
