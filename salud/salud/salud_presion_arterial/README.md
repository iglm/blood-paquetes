# salud_presion_arterial — Presión arterial, rangos de referencia

## Propósito
Código de categoría de referencia AHA para adultos (0 normal <120 y <80; 1 elevada 120–129 y <80; 2 etapa 1: 130–139 o 80–89; 3 etapa 2: ≥140 o ≥90; 4 severa >180 y/o >120), presión de pulso, presión arterial media y promedio de lecturas. Una lectura no diagnostica. Código original de la casa. Referencia: Categorías AHA/ACC verificadas 2026-12-29 en https://www.heart.org/en/health-topics/high-blood-pressure/the-facts-about-high-blood-pressure Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn category_code(systolic: f64, diastolic: f64) -> i64 {`
- `pub fn pulse_pressure(systolic: f64, diastolic: f64) -> f64 {`
- `pub fn mean_arterial_pressure(systolic: f64, diastolic: f64) -> f64 {`
- `pub fn average_readings(values: [f64]) -> f64 fails { Error } {`
- `pub fn systolic_variation(values: [f64]) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_presion_arterial.category_code(110.0, 70.0) == 0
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
Producido por Muse 8, carril salud y cuerpo (ola 4) de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
