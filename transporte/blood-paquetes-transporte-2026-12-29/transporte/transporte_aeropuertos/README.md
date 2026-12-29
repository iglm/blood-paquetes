# transporte_aeropuertos — Aeropuertos y códigos

## Propósito
Estructura de códigos de tres letras por códigos ASCII (A=65 a Z=90), diferencia de husos y plazos genéricos como parámetros; sin directorio de aeropuertos. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn is_uppercase_letter(code: f64) -> bool {`
- `pub fn is_three_letter_code(a: f64, b: f64, c: f64) -> bool {`
- `pub fn code_checksum(a: f64, b: f64, c: f64) -> f64 {`
- `pub fn timezone_diff_hours(offset_a: f64, offset_b: f64) -> f64 {`
- `pub fn arrival_local_hour(departure_hour: f64, flight_hours: f64, tz_diff: f64) -> f64 {`
- `pub fn checkin_deadline_minutes(departure_minute: f64, minutes_before: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_aeropuertos.is_uppercase_letter(65.0) == true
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
