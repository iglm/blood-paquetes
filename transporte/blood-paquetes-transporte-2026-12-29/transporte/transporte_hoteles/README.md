# transporte_hoteles — Hoteles y reservas (estructura)

## Propósito
Estructura genérica de estancia: noches, impuestos y cancelación como parámetros; sin reservas reales ni datos personales. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn nights(checkin_day: f64, checkout_day: f64) -> f64 {`
- `pub fn stay_subtotal(nights_value: f64, price_per_night: f64) -> f64 {`
- `pub fn stay_total(subtotal: f64, tax_ratio: f64, fees: f64) -> f64 {`
- `pub fn per_person_per_night(total: f64, people: f64, nights_value: f64) -> f64 {`
- `pub fn cancellation_fee(total: f64, fee_ratio: f64) -> f64 {`
- `pub fn deposit_due(total: f64, deposit_ratio: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_hoteles.nights(10.0, 14.0) == 4.0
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
