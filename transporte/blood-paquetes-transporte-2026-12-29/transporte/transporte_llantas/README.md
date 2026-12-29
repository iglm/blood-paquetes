# transporte_llantas — Llantas

## Propósito
Diámetro total desde rin, ancho y perfil (pulgada exacta 25,4 mm), circunferencia, revoluciones por km y presión psi/bar (1 bar = 14,5037738 psi). Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin reservas reales y sin tarifas, horarios ni normas de país congeladas; verificar siempre la fuente vigente antes de viajar o contratar.

## Funciones
- `pub fn sidewall_mm(width_mm: f64, aspect_ratio: f64) -> f64 {`
- `pub fn overall_diameter_mm(rim_inches: f64, width_mm: f64, aspect_ratio: f64) -> f64 {`
- `pub fn circumference_m(diameter_mm: f64) -> f64 {`
- `pub fn revolutions_per_km(diameter_mm: f64) -> f64 {`
- `pub fn diameter_change_ratio(new_mm: f64, old_mm: f64) -> f64 {`
- `pub fn psi_to_bar(psi: f64) -> f64 {`
- `pub fn bar_to_psi(bar: f64) -> f64 {`

## Ejemplo
```blood
assert transporte_llantas.sidewall_mm(205.0, 55.0) == 112.75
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
