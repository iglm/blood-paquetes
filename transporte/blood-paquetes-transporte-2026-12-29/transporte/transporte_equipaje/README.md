# transporte_equipaje — Equipaje

## Propósito
Peso total, exceso sobre un límite como parámetro, volumen por dimensiones y piezas necesarias; sin reglas de aerolínea congeladas. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn total_weight_kg(a: f64, b: f64, c: f64) -> f64 {`
- `pub fn excess_kg(weight_kg: f64, limit_kg: f64) -> f64 {`
- `pub fn excess_fee(excess: f64, fee_per_kg: f64) -> f64 {`
- `pub fn volume_liters(length_cm: f64, width_cm: f64, height_cm: f64) -> f64 {`
- `pub fn fits_weight_limit(weight_kg: f64, limit_kg: f64) -> bool {`
- `pub fn linear_cm(length_cm: f64, width_cm: f64, height_cm: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_equipaje.total_weight_kg(10.0, 8.0, 5.0) == 23.0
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
